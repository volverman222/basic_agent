from pathlib import Path

import yaml

# Dónde se buscan skills: primero en el proyecto, luego en tu carpeta personal
SKILL_DIRS = [
    Path.cwd() / ".agents" / "skills",
    Path.home() / ".agents" / "skills",
]


def find_skills():
    """Map each skill name to its description and SKILL.md path."""
    skills = {}
    for directory in SKILL_DIRS:
        for path in sorted(directory.glob("*/SKILL.md")):
            try:
                _, frontmatter, _ = path.read_text(encoding="utf-8").split("---", 2)
                meta = yaml.safe_load(frontmatter)
                name = meta["name"]
                description = " ".join(meta["description"].split())
            except (ValueError, KeyError, TypeError, yaml.YAMLError):
                continue  # SKILL.md mal formado: se ignora
            skills.setdefault(name, {"description": description, "path": path})
    return skills


SKILLS = find_skills()


def skills_prompt():
    return "\n".join(f"- {name}: {s['description']}" for name, s in SKILLS.items())


def read_skill(name: str) -> str:
    """Open a skill and return its full instructions."""
    if name not in SKILLS:
        return f"No skill named '{name}'."
    return SKILLS[name]["path"].read_text(encoding="utf-8")
