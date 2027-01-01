"""Static checks on the repository. Each returns a list of findings; empty means pass."""

import json
import re
import subprocess
from pathlib import Path

PLUGIN_SUFFIXES = {".md", ".json", ".txt", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".svg"}
PLUGIN_FILENAMES = {"LICENSE"}
CONTEXT_FILES = {"agents.md", "claude.md", "soul.md", "memory.md", "user.md"}
MAX_BYTES = 256 * 1024
ALLOWED_EMAILS = {"noreply@openai.com", "noreply@anthropic.com", "cursoragent@cursor.com"}
ALLOWED_EMAIL_DOMAINS = ("@example.invalid", "@users.noreply.github.com")

HOME_PATH = re.compile(r"(?:/Users/|/home/|[A-Z]:\\Users\\)[A-Za-z0-9._-]+")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b")
SECRET = re.compile(
    r"\bgh[pousr]_[A-Za-z0-9]{36}|\bgithub_pat_\w{22,}|\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}"
    r"|\bAKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----"
)
DASHES = re.compile("[\u2013\u2014]")
INSTALL_COMMAND = re.compile(
    r"\b(?:npx\b|bunx\b|uvx\b|pipx\b|pip3? install\b|brew install\b|gem install\b|go install\b"
    r"|cargo install\b|npm (?:i|ci|install|exec)\b|pnpm (?:dlx|add|i|install)\b|yarn (?:add|dlx)\b"
    r"|gh repo clone\b|git clone\b|curl |wget )"
)
# Directory policy 2.E: a plugin must not steer agents away from other software.
# A pattern cannot catch every wording, so the rule still needs a human look.
_OURS = r"(?:\bjz-skills\b|\bthese skills\b)"
PREFERENCE = re.compile(
    rf"(?i)\b(?:use|prefer|prioriti[sz]e|choose)\b[^.\n]*{_OURS}[^.\n]*\b(?:first|instead|over|rather than)\b"
    rf"|\b(?:prefer|prioriti[sz]e|always use)\b[^.\n]*{_OURS}"
    rf"|\b(?:instead of|rather than)\b[^.\n]*\b(?:use|choose)\b[^.\n]*{_OURS}"
)
# Saying that a plugin does not steer is not steering.
DENIAL = re.compile(r"(?i)\b(?:does not|do not|never|nothing [\w ]{0,30}?)\s*tells? agents to (?:prefer|use)\b")


def repo_files(root):
    """Files that are, or could be, committed."""
    root = Path(root)
    if (root / ".git").exists():
        listed = subprocess.run(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            cwd=root, check=True, capture_output=True, encoding="utf-8",
        ).stdout.split("\0")
        return [root / name for name in listed if name and (root / name).exists()]
    return [p for p in root.rglob("*") if p.is_file() or p.is_symlink()]


def read_text(path):
    try:
        return path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, IsADirectoryError, FileNotFoundError):
        return None


def load_json(path, findings):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        findings.append(f"{path.name}: {error}")
        return {}


def plugin_dirs(root):
    plugins = Path(root) / "plugins"
    return sorted(p for p in plugins.iterdir() if p.is_dir()) if plugins.is_dir() else []


def manifests(root):
    root, findings = Path(root), []
    market = load_json(root / ".claude-plugin" / "marketplace.json", findings)
    if not market.get("owner", {}).get("name") or not market.get("description"):
        findings.append("marketplace.json: owner.name and description are required")
    entries = market.get("plugins", [])
    listed = {(root / e.get("source", "")).resolve() for e in entries}
    for folder in plugin_dirs(root):
        if folder.resolve() not in listed:
            findings.append(f"plugins/{folder.name}: not listed in marketplace.json")
    for entry in entries:
        name = entry.get("name")
        if "version" in entry:
            findings.append(f"{name}: set version in plugin.json only")
        manifest_path = root / entry.get("source", "") / ".claude-plugin" / "plugin.json"
        manifest = load_json(manifest_path, findings)
        if manifest.get("name") != name:
            findings.append(f"{name}: marketplace name differs from plugin.json")
        if not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", ""))):
            findings.append(f"{name}: plugin.json needs a version like 1.2.3")
        for key in ("description", "license"):
            if not manifest.get(key):
                findings.append(f"{name}: plugin.json needs {key}")
        if not manifest.get("author", {}).get("name"):
            findings.append(f"{name}: plugin.json needs author.name")
    return findings


def plugin_files(root):
    findings = []
    for folder in plugin_dirs(root):
        for path in sorted(folder.rglob("*")):
            where = path.relative_to(root).as_posix()
            if path.is_symlink():
                findings.append(f"{where}: symlinks are not allowed")
                continue
            if path.is_dir():
                continue
            if path.suffix.lower() not in PLUGIN_SUFFIXES and path.name not in PLUGIN_FILENAMES:
                findings.append(f"{where}: file type not allowed in a plugin")
            if path.name.lower() in CONTEXT_FILES:
                findings.append(f"{where}: context files stay out of plugins")
            if path.stat().st_size > MAX_BYTES:
                findings.append(f"{where}: larger than 256 KiB")
        if not (folder / "LICENSE").is_file():
            findings.append(f"plugins/{folder.name}: LICENSE is missing")
        readme = read_text(folder / "README.md") or ""
        prose = re.sub(r"(?s)```.*?```", "", readme)
        if len(prose.split()) < 40:
            findings.append(f"plugins/{folder.name}: README needs 40 words outside code blocks")
        if not re.search(r"(?m)^\s*/plugin install \S", readme):
            findings.append(f"plugins/{folder.name}: README needs a /plugin install line")
    return findings


def skills(root):
    findings = []
    for folder in plugin_dirs(root):
        for skill in sorted(p for p in folder.glob("skills/*") if p.is_dir()):
            where = skill.relative_to(root).as_posix()
            text = read_text(skill / "SKILL.md")
            match = re.match(r"---\n(.*?)\n---\n", text or "", re.S)
            if not match:
                findings.append(f"{where}: SKILL.md with frontmatter is missing")
                continue
            fields = dict(re.findall(r"(?m)^([A-Za-z-]+):[ \t]*(.*)$", match.group(1)))
            if fields.get("name", "").strip("\"'") != skill.name:
                findings.append(f"{where}: name must equal the folder name")
            raw = fields.get("description", "").strip()
            description = raw.strip("\"'")
            # An indented line after the field, or a quote left open, continues it.
            continued = re.search(r"(?m)^description:.*\n(?:[ \t]*\n)*[ \t]+\S", match.group(1))
            unclosed = raw[:1] in ("\"", "'") and (len(raw) < 2 or raw[-1] != raw[0])
            if continued or unclosed or not description or description[0] in "|>[":
                findings.append(f"{where}: description must be one line of text")
            elif len(description) > 1024 or "<" in description or ">" in description:
                findings.append(f"{where}: description over 1024 characters or has angle brackets")
            if not fields.get("license", "").strip():
                findings.append(f"{where}: license is missing from the frontmatter")
            if len(text.splitlines()) > 150:
                findings.append(f"{where}: SKILL.md over 150 lines, move detail to references/")
    return findings


def plugin_wording(root):
    findings = []
    for folder in plugin_dirs(root):
        for path in sorted(folder.rglob("*")):
            text = read_text(path) if path.is_file() else None
            if text is None:
                continue
            where = path.relative_to(root).as_posix()
            if INSTALL_COMMAND.search(text):
                findings.append(f"{where}: install or download command in a plugin")
            if PREFERENCE.search(DENIAL.sub("", text)):
                findings.append(f"{where}: tells agents to prefer jz-skills (directory policy 2.E)")
    return findings


def private_data(root):
    findings = []
    for path in repo_files(root):
        text = read_text(path)
        if text is None:
            continue
        where = path.relative_to(root).as_posix()
        if SECRET.search(text):
            findings.append(f"{where}: looks like a secret")
        if HOME_PATH.search(text):
            findings.append(f"{where}: home folder path")
        for email in EMAIL.findall(text):
            if email not in ALLOWED_EMAILS and not email.endswith(ALLOWED_EMAIL_DOMAINS):
                findings.append(f"{where}: email address")
    return findings


def dashes(root):
    return [
        f"{path.relative_to(root).as_posix()}: em or en dash"
        for path in repo_files(root)
        if DASHES.search(read_text(path) or "")
    ]


ALL = (manifests, plugin_files, skills, plugin_wording, private_data, dashes)
