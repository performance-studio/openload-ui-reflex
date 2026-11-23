"""Generate Pydantic transport models from the pinned OpenLoad API contract."""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "openload" / "core" / "api" / "generated"
MODELS = OUTPUT_DIR / "models.py"
METADATA = OUTPUT_DIR / "contract.json"


def contract_spec() -> Path:
    if explicit := os.getenv("OPENLOAD_CORE_SPEC"):
        return Path(explicit).resolve()
    if checkout := os.getenv("OPENLOAD_CORE_CHECKOUT"):
        root = Path(checkout).resolve()
    else:
        root = ROOT.parent / "openload-core"
    spec = root / "adapters" / "http" / "openapi" / "spec" / "openapi.yaml"
    if not spec.is_file():
        raise SystemExit(f"OpenAPI contract not found: {spec}")
    return spec


def generate(output_dir: Path, spec: Path) -> None:
    executable = Path(sys.executable).with_name("datamodel-codegen")
    if not executable.is_file():
        executable = shutil.which("datamodel-codegen")
    if executable is None:
        raise SystemExit("datamodel-codegen is not installed; run make install")
    output_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            executable,
            "--input",
            str(spec),
            "--input-file-type",
            "openapi",
            "--output",
            str(output_dir / "models.py"),
            "--output-model-type",
            "pydantic_v2.BaseModel",
            "--target-python-version",
            "3.14",
            "--use-standard-collections",
            "--use-union-operator",
            "--disable-timestamp",
            "--use-double-quotes",
            "--formatters",
            "black",
            "isort",
        ],
        check=True,
    )
    metadata = {
        "core_ref": (ROOT / "OPENLOAD_CORE_REF").read_text().strip(),
        "spec_sha256": hashlib.sha256(spec.read_bytes()).hexdigest(),
    }
    (output_dir / "contract.json").write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    spec = contract_spec()
    if not args.check:
        generate(OUTPUT_DIR, spec)
        return

    with tempfile.TemporaryDirectory() as temporary:
        generated = Path(temporary)
        generate(generated, spec)
        for name in ("models.py", "contract.json"):
            expected = generated / name
            actual = OUTPUT_DIR / name
            if not actual.is_file() or actual.read_bytes() != expected.read_bytes():
                raise SystemExit(f"Generated contract files are stale: {name}; run make generate")
    print("Generated UI transport models match the pinned contract")


if __name__ == "__main__":
    main()
