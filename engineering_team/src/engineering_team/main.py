#!/usr/bin/env python
import os
import warnings
from pathlib import Path
from typing import List

from engineering_team.crew import EngineeringTeam

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Project root: engineering_team/ (not src/)
PROJECT_ROOT = Path(__file__).resolve().parents[3]
OUTPUT_DIR = PROJECT_ROOT / "output"

DEFAULT_MODULE_NAME = "module.py"
DEFAULT_CLASS_NAME = "Module"


def _combine_idea_and_requirements(idea: str, requirements_text: str) -> str:
    idea_clean = (idea or "").strip()
    req_clean = (requirements_text or "").strip()

    if idea_clean and req_clean:
        return f"Idea:\n{idea_clean}\n\nRequirements:\n{req_clean}"
    if req_clean:
        return req_clean
    if idea_clean:
        return f"Idea:\n{idea_clean}"

    raise ValueError("Provide either an idea or requirements (or both).")


def run_crew(
    *,
    idea: str,
    requirements_text: str,
    module_name: str,
    class_name: str,
) -> List[str]:
    """
    Run the crew using user-provided `idea` and `requirements_text`.
    Returns the output file paths the crew writes.
    """
    if not (module_name or "").strip():
        raise ValueError("module_name is required")
    if not (class_name or "").strip():
        raise ValueError("class_name is required")
    if not (requirements_text or "").strip():
        raise ValueError("requirements_text is required")

    # Ensure module_name ends with .py
    if not module_name.strip().endswith(".py"):
        module_name = module_name.strip() + ".py"

    # Derive the Python import name (strip .py extension)
    module_import_name = Path(module_name).stem
    if not module_import_name.isidentifier():
        raise ValueError(
            f"'{module_import_name}' is not a valid Python identifier. "
            "Module names must start with a letter or underscore (e.g., 'account.py', not '3.py')."
        )

    combined_requirements = _combine_idea_and_requirements(idea, requirements_text)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    inputs = {
        "requirements": combined_requirements,
        "module_name": module_name,
        "module_import_name": module_import_name,
        "class_name": class_name,
    }

    old_cwd = os.getcwd()
    os.chdir(PROJECT_ROOT)
    try:
        EngineeringTeam().crew().kickoff(inputs=inputs)
    finally:
        os.chdir(old_cwd)

    # These correspond to `output_file` fields in `config/tasks.yaml`
    design_path = OUTPUT_DIR / f"{module_name}_design.md"
    code_path = OUTPUT_DIR / module_name
    frontend_path = OUTPUT_DIR / "app.py"
    test_path = OUTPUT_DIR / f"test_{module_name}"

    paths: List[str] = []
    for p in [design_path, code_path, frontend_path, test_path]:
        if p.exists():
            paths.append(str(p))
        else:
            paths.append(f"Missing: {p}")
    return paths


def run() -> None:
    raise RuntimeError("Use `run_crew(...)` from code, or use the Gradio UI (`engineering_team.gradio_ui`).")


if __name__ == "__main__":
    run()