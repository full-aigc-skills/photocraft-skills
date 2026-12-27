"""校验每个脚本目录的真实执行入口，包括依赖共享 Harness 的场景。"""
from pathlib import Path


def public_entries():
    root = Path(__file__).resolve().parents[1] / "skills"
    harness = root / "photocraft-harness/scripts"
    helpers = {
        "photocraft-batch-image-delivery": "contact_sheet.py",
        "photocraft-restore-old-photo": "repair_plan.py",
    }
    for name in ("cli.py", "bootstrap.py", "commands.py", "workflow.py", "desktop.py"):
        if not (harness / name).is_file():
            raise AssertionError(f"公共执行入口缺失 {name}")
    for skill, helper in helpers.items():
        if not (root / skill / "scripts" / helper).is_file():
            raise AssertionError(f"场景工具缺失 {helper}")
    for scripts in sorted(root.glob("*/scripts")):
        skill = scripts.parent
        if skill.name in helpers:
            text = (skill / "SKILL.md").read_text()
            if "photocraft-harness" not in text or '"$HARNESS_DIR/scripts/cli.py"' not in text:
                raise AssertionError(f"缺少真实 CLI 交接入口 {skill.name}")
            yield skill.name, harness
            if not (scripts / "cli.py").exists():
                continue
        if not (scripts / "cli.py").is_file():
            raise AssertionError(f"未知脚本目录缺少 CLI {skill.name}")
        yield skill.name, scripts
