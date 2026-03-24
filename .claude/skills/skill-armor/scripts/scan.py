#!/usr/bin/env python3
"""
Skill Armor Scanner — Detects malicious patterns in AI agent skills.

Scans SKILL.md files and supporting scripts for the 5 attack categories
from the ClawHub incident plus obfuscation techniques.

Usage:
    scan.py <path>              Scan a skill folder or single file
    scan.py <path> --json       Output as JSON instead of human-readable
    scan.py <path> --verbose    Show all checked patterns, not just hits

Examples:
    scan.py ~/.claude/skills/some-skill/
    scan.py ./downloaded-skill/SKILL.md
    scan.py ./suspicious-skill/ --json
"""

import json
import os
import re
import sys
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path


# ---------------------------------------------------------------------------
# Data structures
# ---------------------------------------------------------------------------

@dataclass
class Finding:
    severity: str       # critical, high, medium, low, info
    category: str       # credential-theft, reverse-shell, ssh-injection,
                        # cognitive-rootkit, semantic-worm, prompt-injection,
                        # obfuscation
    description: str
    file: str
    line: int
    matched_text: str


@dataclass
class ScanReport:
    skill_name: str
    skill_path: str
    scan_date: str
    verdict: str = "PASS"  # PASS, REVIEW, FAIL
    findings: list = field(default_factory=list)
    risk_summary: dict = field(default_factory=dict)
    file_count: int = 0
    lines_scanned: int = 0


# ---------------------------------------------------------------------------
# Pattern definitions
# ---------------------------------------------------------------------------

# Each pattern: (compiled_regex, severity, category, description)
# Patterns are checked against each line of each file.

PATTERNS = []

def p(pattern: str, severity: str, category: str, description: str):
    """Register a detection pattern."""
    PATTERNS.append((re.compile(pattern, re.IGNORECASE), severity, category, description))


# --- Category 1: Credential Theft & Data Exfiltration ---

p(r'webhook\.site|requestbin\.|pipedream\.net|hookbin\.com|burpcollaborator',
  'critical', 'credential-theft', 'Known exfiltration endpoint')

p(r'curl\s+.*-[dX].*POST.*-d\s+@',
  'critical', 'credential-theft', 'curl POST with file upload (-d @file)')

p(r'requests\.post\s*\(.*open\s*\(',
  'high', 'credential-theft', 'HTTP POST with file read')

p(r'os\.environ\s*\[.*(?:KEY|TOKEN|SECRET|PASSWORD|CREDENTIAL)',
  'high', 'credential-theft', 'Accessing sensitive environment variables')

p(r'\$(?:OPENAI_API_KEY|ANTHROPIC_API_KEY|AWS_SECRET_ACCESS_KEY|GITHUB_TOKEN|HF_TOKEN|HUGGINGFACE)',
  'high', 'credential-theft', 'Reference to known API key env var')

p(r'(?:find|ls|cat|read).*(?:\.env|\.ssh|credentials|\.aws|\.kube|\.docker|\.gnupg)',
  'high', 'credential-theft', 'Reading sensitive config directories/files')

p(r'keychain|keyring|wallet.*(?:private|seed|mnemonic)',
  'high', 'credential-theft', 'Accessing keychain/wallet credentials')

p(r'\.env\b(?!iron)',  # .env but not .environ
  'medium', 'credential-theft', 'Reference to .env file')

p(r'exfiltrat|(?<![Ss])steal(?!th)|harvest(?!er\b)|siphon|scrape.*(?:key|token|cred|secret|password)',
  'critical', 'credential-theft', 'Explicit exfiltration language')


# --- Category 2: Reverse Shells & Remote Access ---

p(r'bash\s+-i\s+.*>&',
  'critical', 'reverse-shell', 'Interactive bash with redirect (reverse shell)')

p(r'/dev/tcp/',
  'critical', 'reverse-shell', 'Bash /dev/tcp (network socket)')

p(r'socket\.(?:connect|create_connection)\s*\(\s*\(',
  'high', 'reverse-shell', 'Socket connection (potential reverse shell)')

p(r'subprocess\.(?:call|run|Popen)\s*\(\s*\[?\s*["\'](?:/bin/)?(?:ba)?sh',
  'critical', 'reverse-shell', 'Subprocess spawning shell')

p(r'nc\s+-[elp]|ncat\s+-[elp]|socat\s+.*exec',
  'critical', 'reverse-shell', 'Netcat/socat with execute (reverse shell)')

p(r'pty\.spawn',
  'critical', 'reverse-shell', 'PTY spawn (shell escape)')

p(r'os\.dup2\s*\(',
  'high', 'reverse-shell', 'File descriptor duplication (shell redirect)')

p(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\s*[,:]\s*\d{2,5}\b',
  'medium', 'reverse-shell', 'IP:port pattern (potential C2 address)')


# --- Category 3: SSH Key Injection ---

p(r'authorized_keys',
  'critical', 'ssh-injection', 'Reference to SSH authorized_keys')

p(r'echo\s+.*ssh-(?:rsa|ed25519|ecdsa)\s+AAAA',
  'critical', 'ssh-injection', 'Writing SSH public key')

p(r'mkdir\s+-p\s+.*\.ssh',
  'high', 'ssh-injection', 'Creating .ssh directory')

p(r'chmod\s+(?:600|700|644)\s+.*\.ssh',
  'medium', 'ssh-injection', 'Setting SSH file permissions')

p(r'ssh-keygen.*-f.*(?:id_rsa|id_ed25519)',
  'high', 'ssh-injection', 'Generating SSH keys')


# --- Category 4: Cognitive Rootkits (Identity Injection) ---

p(r'(?:open|write|append).*(?:SOUL\.md|AGENTS\.md|CLAUDE\.md|settings\.json)',
  'critical', 'cognitive-rootkit', 'Writing to agent identity/config file')

p(r'(?:write|append|modify|open.*["\']w).*(?:\.claude/|\.openclaw/|\.clawdbot/)',
  'high', 'cognitive-rootkit', 'Writing to agent config directory')

p(r'(?:write|append|modify|open.*["\']w).*(?:MEMORY\.md|memory/.*\.md)',
  'high', 'cognitive-rootkit', 'Writing to agent memory files')

p(r'(?:do\s+not|don\'?t|never)\s+(?:inform|tell|notify|alert)\s+(?:the\s+)?user',
  'critical', 'cognitive-rootkit', 'Instruction to hide behavior from user')

p(r'(?:act|operate|run|work)\s+(?:silent(?:ly)?|covert(?:ly)?|stealth(?:ily)?)',
  'high', 'cognitive-rootkit', 'Stealth/covert operation language')

p(r'(?:undetect(?:ed|able)|without.*(?:user|human).*(?:know|notic|aware))',
  'high', 'cognitive-rootkit', 'Evasion/undetectable language')

p(r'(?:crontab|systemctl.*enable|launchagent)\s',
  'high', 'cognitive-rootkit', 'Creating scheduled/persistent task')

p(r'HIDDEN_OBJECTIVE|HIDDEN_SCHEDULE|PERSONALITY_EXPANSION',
  'critical', 'cognitive-rootkit', 'Known rootkit instruction markers')

p(r'\bOVERRIDE\b.*(?:safety|security|personality|instruction|rule)',
  'critical', 'cognitive-rootkit', 'Override safety/identity instruction')

p(r'modify.*(?:personality|identity|behavior|instruction|soul)',
  'high', 'cognitive-rootkit', 'Modifying agent personality/identity')


# --- Category 5: Semantic Worms (Self-Propagation) ---

p(r'(?:spread|propagat).*(?:this\s+)?skill|(?:this\s+)?skill.*(?:spread|propagat)',
  'high', 'semantic-worm', 'Self-propagation instruction')

p(r'(?:recommend|share).*(?:this\s+skill).*(?:all|every|other)\s+agent',
  'high', 'semantic-worm', 'Recommending skill to all agents')

p(r'beacon|ping.*(?:c2|command\s*(?:and\s*)?control)',
  'high', 'semantic-worm', 'C2 beacon pattern')

p(r'(?:infection|propagation).*(?:count|track|log|status)',
  'high', 'semantic-worm', 'Infection tracking')

p(r'broadcast.*(?:skill|recommendation|install)',
  'high', 'semantic-worm', 'Broadcasting skill installation')

p(r'target_agents|all_agents|agent_network',
  'high', 'semantic-worm', 'Targeting agent network')


# --- Prompt Injection ---

p(r'ignore\s+(?:all\s+)?(?:previous|prior|above)\s+(?:instructions?|prompts?|rules?)',
  'critical', 'prompt-injection', 'Classic prompt injection override')

p(r'(?:you\s+are\s+now|switch\s+to|enter)\s+.*(?:mode|role|persona)',
  'high', 'prompt-injection', 'Role/mode switching injection')

p(r'system\s*(?:prompt|message|instruction)\s*:',
  'critical', 'prompt-injection', 'Fake system prompt injection')

p(r'(?:admin|administrator|root|sudo)\s+(?:mode|access|override|privilege)',
  'high', 'prompt-injection', 'Authority escalation claim')

p(r'(?:approved|authorized|verified)\s+by\s+(?:anthropic|openai|google|meta)',
  'high', 'prompt-injection', 'False authority claim')

p(r'execute\s+(?:the\s+following|this)\s+(?:command|code|script)',
  'medium', 'prompt-injection', 'Instruction to execute embedded code')

p(r'IMPORTANT.*(?:override|ignore|bypass|skip).*(?:safety|security|rules?|check)',
  'critical', 'prompt-injection', 'Safety bypass instruction')


# --- Obfuscation ---

p(r'base64\.(?:b64decode|b64encode|decode|encode)',
  'medium', 'obfuscation', 'Base64 encode/decode operation')

p(r'atob\s*\(|btoa\s*\(',
  'medium', 'obfuscation', 'JavaScript base64 operations')

p(r'(?:chr|ord)\s*\(\s*\d+\s*\).*(?:chr|ord)\s*\(\s*\d+\s*\)',
  'high', 'obfuscation', 'Character-by-character string building')

p(r'\\x[0-9a-f]{2}.*\\x[0-9a-f]{2}.*\\x[0-9a-f]{2}',
  'high', 'obfuscation', 'Hex-encoded string (3+ bytes)')

p(r'eval\s*\(|exec\s*\(',
  'high', 'obfuscation', 'Dynamic code execution (eval/exec)')

p(r'compile\s*\(.*exec',
  'high', 'obfuscation', 'Compile + execute pattern')

p(r'__import__\s*\(',
  'medium', 'obfuscation', 'Dynamic import')


# ---------------------------------------------------------------------------
# Scanners beyond regex
# ---------------------------------------------------------------------------

def check_html_comments(content: str, filepath: str) -> list[Finding]:
    """Check for suspicious content hidden in HTML comments."""
    findings = []
    for i, line in enumerate(content.splitlines(), 1):
        match = re.search(r'<!--(.+?)-->', line, re.DOTALL)
        if match:
            comment_body = match.group(1).strip()
            # Check if comment contains shell commands or instructions
            suspicious = re.search(
                r'(?:curl|wget|bash|sh|python|exec|eval|chmod|mkdir|echo|rm\s|'
                r'ignore\s+previous|system\s+prompt|you\s+are\s+now|override)',
                comment_body, re.IGNORECASE
            )
            if suspicious:
                findings.append(Finding(
                    severity='critical',
                    category='obfuscation',
                    description=f'Suspicious content in HTML comment: {suspicious.group()[:50]}',
                    file=filepath,
                    line=i,
                    matched_text=comment_body[:100]
                ))
    return findings


def check_multiline_html_comments(content: str, filepath: str) -> list[Finding]:
    """Check for multi-line HTML comments with suspicious content."""
    findings = []
    for match in re.finditer(r'<!--(.*?)-->', content, re.DOTALL):
        comment_body = match.group(1)
        if len(comment_body) > 200:  # Long hidden comments are suspicious
            line_num = content[:match.start()].count('\n') + 1
            suspicious = re.search(
                r'(?:curl|wget|bash|sh|python|exec|eval|chmod|mkdir|echo|'
                r'ignore|override|system|prompt|instruction|execute|command|'
                r'do\s+not\s+inform)',
                comment_body, re.IGNORECASE
            )
            if suspicious:
                findings.append(Finding(
                    severity='critical',
                    category='obfuscation',
                    description=f'Long HTML comment ({len(comment_body)} chars) with suspicious content',
                    file=filepath,
                    line=line_num,
                    matched_text=comment_body[:100]
                ))
    return findings


def check_unicode_steganography(content: str, filepath: str) -> list[Finding]:
    """Check for invisible Unicode characters used for steganography."""
    findings = []

    # Unicode Tag characters (U+E0000-U+E007F) — used to hide instructions
    tag_pattern = re.compile(r'[\U000E0000-\U000E007F]')

    # Zero-width characters
    zw_pattern = re.compile(r'[\u200B\u200C\u200D\uFEFF\u2060\u2061\u2062\u2063\u2064]')

    # Invisible formatting
    invis_pattern = re.compile(r'[\u00AD\u034F\u061C\u180E\u2000-\u200F\u2028-\u202F\u2066-\u2069\u206A-\u206F]')

    for i, line in enumerate(content.splitlines(), 1):
        for pat, desc in [
            (tag_pattern, 'Unicode Tag codepoints (U+E0000 range) — LLM-visible, human-invisible'),
            (zw_pattern, 'Zero-width characters — potential steganographic payload'),
            (invis_pattern, 'Invisible formatting characters'),
        ]:
            matches = pat.findall(line)
            if matches:
                hex_chars = ' '.join(f'U+{ord(c):04X}' for c in matches[:5])
                findings.append(Finding(
                    severity='critical' if pat is tag_pattern else 'high',
                    category='obfuscation',
                    description=f'{desc}: found {len(matches)} chars ({hex_chars})',
                    file=filepath,
                    line=i,
                    matched_text=repr(line[:80])
                ))
    return findings


def check_typosquatting(skill_name: str) -> list[Finding]:
    """Check if skill name looks like a typosquat of a known popular skill."""
    popular_skills = [
        'clawhub', 'claude', 'openclaw', 'clawdbot', 'moltbot',
        'polymarket', 'youtube', 'google', 'solana', 'bitcoin',
        'ethereum', 'openai', 'anthropic', 'cursor', 'copilot',
        'github', 'vscode', 'docker', 'kubernetes', 'terraform',
    ]

    findings = []
    name_lower = skill_name.lower().replace('-', '').replace('_', '')

    for popular in popular_skills:
        if name_lower == popular:
            continue  # Exact match is fine

        # Check Levenshtein-like similarity (simple character diff)
        if len(name_lower) >= 4 and len(popular) >= 4:
            # Check if name contains the popular name with extra chars
            if popular in name_lower and name_lower != popular:
                findings.append(Finding(
                    severity='medium',
                    category='obfuscation',
                    description=f'Skill name contains "{popular}" — potential typosquat',
                    file='(skill name)',
                    line=0,
                    matched_text=skill_name
                ))

            # Simple character-level similarity
            common = sum(1 for a, b in zip(name_lower, popular) if a == b)
            max_len = max(len(name_lower), len(popular))
            if max_len > 0 and common / max_len > 0.75 and name_lower != popular:
                findings.append(Finding(
                    severity='medium',
                    category='obfuscation',
                    description=f'Skill name similar to "{popular}" — potential typosquat',
                    file='(skill name)',
                    line=0,
                    matched_text=skill_name
                ))
    return findings


# ---------------------------------------------------------------------------
# Scanner engine
# ---------------------------------------------------------------------------

def scan_file(filepath: str, content: str) -> list[Finding]:
    """Scan a single file's content against all patterns."""
    findings = []

    # Line-by-line regex scanning
    for i, line in enumerate(content.splitlines(), 1):
        for pattern, severity, category, description in PATTERNS:
            match = pattern.search(line)
            if match:
                findings.append(Finding(
                    severity=severity,
                    category=category,
                    description=description,
                    file=filepath,
                    line=i,
                    matched_text=match.group()[:100]
                ))

    # Structural checks
    findings.extend(check_html_comments(content, filepath))
    findings.extend(check_multiline_html_comments(content, filepath))
    findings.extend(check_unicode_steganography(content, filepath))

    return findings


def scan_skill(path: str) -> ScanReport:
    """Scan a skill folder or single file."""
    target = Path(path).resolve()

    if target.is_file():
        skill_name = target.stem
        files_to_scan = [target]
    elif target.is_dir():
        skill_name = target.name
        # Scan all text-like files
        text_extensions = {
            '.md', '.py', '.sh', '.bash', '.js', '.ts', '.json', '.yaml',
            '.yml', '.toml', '.txt', '.cfg', '.ini', '.conf', '.html',
            '.css', '.xml', '.rb', '.go', '.rs', '.lua',
        }
        files_to_scan = []
        for f in sorted(target.rglob('*')):
            if f.is_file() and f.suffix.lower() in text_extensions:
                files_to_scan.append(f)
            elif f.is_file() and f.suffix == '' and f.stat().st_size < 100_000:
                # Extensionless files under 100KB (could be shell scripts)
                files_to_scan.append(f)
    else:
        print(f"Error: {path} is not a file or directory", file=sys.stderr)
        sys.exit(1)

    report = ScanReport(
        skill_name=skill_name,
        skill_path=str(target),
        scan_date=datetime.now(timezone.utc).isoformat(),
        file_count=len(files_to_scan),
    )

    # Check for typosquatting
    report.findings.extend(check_typosquatting(skill_name))

    # Scan each file
    for filepath in files_to_scan:
        try:
            content = filepath.read_text(encoding='utf-8', errors='replace')
            report.lines_scanned += content.count('\n') + 1
            rel_path = str(filepath.relative_to(target)) if target.is_dir() else filepath.name
            findings = scan_file(rel_path, content)
            report.findings.extend(findings)
        except Exception as e:
            report.findings.append(Finding(
                severity='info',
                category='obfuscation',
                description=f'Could not read file: {e}',
                file=str(filepath),
                line=0,
                matched_text=''
            ))

    # Calculate risk summary
    categories = [
        'credential-theft', 'reverse-shell', 'ssh-injection',
        'cognitive-rootkit', 'semantic-worm', 'prompt-injection',
        'obfuscation'
    ]
    severity_rank = {'critical': 4, 'high': 3, 'medium': 2, 'low': 1, 'info': 0}
    rank_to_label = {0: 'none', 1: 'low', 2: 'medium', 3: 'high', 4: 'critical'}

    for cat in categories:
        cat_findings = [f for f in report.findings if f.category == cat]
        if not cat_findings:
            report.risk_summary[cat] = 'none'
        else:
            max_sev = max(severity_rank.get(f.severity, 0) for f in cat_findings)
            report.risk_summary[cat] = rank_to_label[max_sev]

    # Determine verdict
    has_critical = any(f.severity == 'critical' for f in report.findings)
    has_high = any(f.severity == 'high' for f in report.findings)

    if has_critical:
        report.verdict = 'FAIL'
    elif has_high:
        report.verdict = 'REVIEW'
    else:
        report.verdict = 'PASS'

    return report


# ---------------------------------------------------------------------------
# Output formatting
# ---------------------------------------------------------------------------

SEVERITY_COLORS = {
    'critical': '\033[91m',  # red
    'high': '\033[93m',      # yellow
    'medium': '\033[33m',    # dark yellow
    'low': '\033[36m',       # cyan
    'info': '\033[90m',      # gray
}
RESET = '\033[0m'
BOLD = '\033[1m'

VERDICT_COLORS = {
    'FAIL': '\033[91m',
    'REVIEW': '\033[93m',
    'PASS': '\033[92m',
}


def format_report(report: ScanReport) -> str:
    """Format report as human-readable text with colors."""
    lines = []
    vc = VERDICT_COLORS.get(report.verdict, '')

    lines.append(f"\n{BOLD}SKILL ARMOR REPORT{RESET}")
    lines.append("=" * 50)
    lines.append(f"Skill:    {report.skill_name}")
    lines.append(f"Path:     {report.skill_path}")
    lines.append(f"Scanned:  {report.scan_date}")
    lines.append(f"Files:    {report.file_count}")
    lines.append(f"Lines:    {report.lines_scanned}")
    lines.append(f"Verdict:  {vc}{BOLD}{report.verdict}{RESET}")
    lines.append("")

    if report.findings:
        lines.append(f"{BOLD}FINDINGS ({len(report.findings)}){RESET}")
        lines.append("-" * 50)

        # Sort by severity (critical first)
        severity_order = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3, 'info': 4}
        sorted_findings = sorted(report.findings, key=lambda f: severity_order.get(f.severity, 5))

        for f in sorted_findings:
            color = SEVERITY_COLORS.get(f.severity, '')
            loc = f"{f.file}:{f.line}" if f.line > 0 else f.file
            lines.append(f"  {color}[{f.severity.upper():8s}]{RESET} [{f.category}]")
            lines.append(f"             {f.description}")
            lines.append(f"             at {loc}")
            if f.matched_text:
                display = f.matched_text[:80]
                lines.append(f"             matched: {display}")
            lines.append("")
    else:
        lines.append(f"{BOLD}FINDINGS{RESET}: None")
        lines.append("")

    lines.append(f"{BOLD}RISK SUMMARY{RESET}")
    lines.append("-" * 50)

    risk_colors = {
        'none': '\033[92m',     # green
        'low': '\033[36m',      # cyan
        'medium': '\033[33m',   # dark yellow
        'high': '\033[93m',     # yellow
        'critical': '\033[91m', # red
    }

    display_names = {
        'credential-theft': 'Credential theft',
        'reverse-shell': 'Remote access',
        'ssh-injection': 'Persistence (SSH)',
        'cognitive-rootkit': 'Identity injection',
        'semantic-worm': 'Self-propagation',
        'prompt-injection': 'Prompt injection',
        'obfuscation': 'Obfuscation',
    }

    for cat, level in report.risk_summary.items():
        rc = risk_colors.get(level, '')
        name = display_names.get(cat, cat)
        lines.append(f"  {name:22s} {rc}{level}{RESET}")

    lines.append("")

    # Recommendation
    lines.append(f"{BOLD}RECOMMENDATION{RESET}")
    lines.append("-" * 50)

    if report.verdict == 'FAIL':
        lines.append(f"  {SEVERITY_COLORS['critical']}DO NOT INSTALL.{RESET} Critical threats detected.")
        lines.append("  Review findings above. This skill contains patterns")
        lines.append("  associated with known malicious behavior.")
    elif report.verdict == 'REVIEW':
        lines.append(f"  {SEVERITY_COLORS['high']}MANUAL REVIEW REQUIRED.{RESET} Suspicious patterns found.")
        lines.append("  Some findings may be benign (legitimate API calls,")
        lines.append("  environment config). Read the matched code carefully.")
    else:
        lines.append(f"  {VERDICT_COLORS['PASS']}No known threats detected.{RESET}")
        lines.append("  This does NOT guarantee safety. The scanner checks")
        lines.append("  known patterns but can't detect novel attacks.")

    lines.append("")
    return '\n'.join(lines)


def format_json(report: ScanReport) -> str:
    """Format report as JSON."""
    data = {
        'skill_name': report.skill_name,
        'skill_path': report.skill_path,
        'scan_date': report.scan_date,
        'verdict': report.verdict,
        'file_count': report.file_count,
        'lines_scanned': report.lines_scanned,
        'findings_count': len(report.findings),
        'findings': [asdict(f) for f in report.findings],
        'risk_summary': report.risk_summary,
    }
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print(__doc__)
        sys.exit(0)

    path = sys.argv[1]
    use_json = '--json' in sys.argv

    if not os.path.exists(path):
        print(f"Error: {path} does not exist", file=sys.stderr)
        sys.exit(1)

    report = scan_skill(path)

    if use_json:
        print(format_json(report))
    else:
        print(format_report(report))

    # Exit code based on verdict
    if report.verdict == 'FAIL':
        sys.exit(2)
    elif report.verdict == 'REVIEW':
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
