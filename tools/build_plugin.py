"""Validate local plugin structure and create a clean ZIP, excluding repo tooling."""
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugin"

def validate_package() -> None:
    m = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", m["name"]), "Invalid name"
    assert re.fullmatch(r"\d+\.\d+\.\d+", m["version"]), "Invalid version"
    assert m["description"]
    assert m["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
    assert "mcpServers" not in m and not (PLUGIN / "mcp.json").exists(), "Must be skills-only"
    i = m["extensions"]["com.openai"]["interface"]
    for field, chars in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000), ("developerName", 80)):
        assert 0 < len(i[field]) <= chars, f"Bad listing field: {field}"
    assert i["category"]
    for key in ("composerIcon", "logo"):
        asset = i[key]
        path = (PLUGIN / asset).resolve()
        assert asset.startswith("./") and path.is_relative_to(PLUGIN) and path.is_file()
        assert path.stat().st_size <= 5 * 1024 * 1024
    for prompt in i["defaultPrompt"]:
        assert len(prompt) <= 128 and "@" not in prompt
    skills = list((PLUGIN / "skills").glob("*/SKILL.md"))
    assert skills, "No skills"
    for skill in skills:
        text = skill.read_text(encoding="utf-8")
        assert text.startswith("---\nname: " + skill.parent.name + "\ndescription: ")
        assert "\n---\n" in text
        for ref in re.findall(r"\]\((references/[^)]+)\)", text):
            assert (skill.parent / ref).is_file(), f"Missing reference {ref}"
    for path in PLUGIN.rglob("*"):
        assert not path.is_symlink(), f"Unexpected symlink {path}"
        if path.is_file():
            assert path.suffix in {".json", ".svg", ".md"}, f"Unexpected file {path}"

def build() -> Path:
    validate_package()
    version = json.loads((PLUGIN / "plugin.json").read_text())["version"]
    output = ROOT / "dist" / f"kino-pro-community-{version}-plugin.zip"
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, "w", ZIP_DEFLATED) as z:
        for path in sorted(PLUGIN.rglob("*")):
            if path.is_file():
                z.write(path, path.relative_to(PLUGIN).as_posix())
        z.write(ROOT / "LICENSE", "LICENSE")
    with ZipFile(output) as z:
        assert z.testzip() is None
        assert "plugin.json" in z.namelist()
        assert "skills/kino-pro-community/SKILL.md" in z.namelist()
    return output

if __name__ == "__main__":
    print(f"PASS: local structural validation. Archive: {build()}")
