"""Verify generated content and a template update preserves a local file."""
from pathlib import Path
import subprocess
import tempfile

source = Path(__file__).resolve().parents[1]

def run(*args, cwd=None):
    subprocess.run(args, cwd=cwd, check=True)

with tempfile.TemporaryDirectory() as folder:
    target = Path(folder) / "hello-protopipe"
    run("copier", "copy", "--defaults", "--data=project_name=true", "--vcs-ref=HEAD", str(source), str(target))
    assert (target / ".copier-answers.yml").exists()
    assert 'name: "true"' in (target / "compose.yaml").read_text()
    assert not (target / "scaffold").exists()
    assert "Generated from Protopipe Scaffold" in (target / "README.md").read_text()
    assert not (target / "tooling/verify-generated.sh").exists()
    import json
    config = subprocess.check_output(
        ["docker", "compose", "-f", "compose.yaml", "--profile", "ci", "config", "--format", "json"],
        cwd=target, text=True)
    assert json.loads(config)["name"] == "true"
    assert (target / "skills/grill-session/SKILL.md").exists()
    run("git", "init", cwd=target)
    run("git", "config", "user.email", "test@example.invalid", cwd=target)
    run("git", "config", "user.name", "Template Test", cwd=target)
    (target / "product-notes.md").write_text("Product-owned content.\n")
    run("git", "add", ".", cwd=target)
    run("git", "commit", "-qm", "Generated project", cwd=target)
    clone = Path(folder) / "fresh-clone"
    run("git", "clone", "--quiet", str(target), str(clone))
    cloned = subprocess.check_output(
        ["docker", "compose", "-f", "compose.yaml", "--profile", "ci", "config", "--format", "json"],
        cwd=clone, text=True)
    assert json.loads(cloned)["name"] == "true"
    run("copier", "update", "--defaults", "--vcs-ref=HEAD", cwd=target)
    assert (target / "product-notes.md").read_text() == "Product-owned content.\n"
    run("docker", "compose", "--profile", "ci", "config", "--quiet", cwd=target)
print("Generation and repeat update passed")
