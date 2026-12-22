"""Restore the bundled US English model offline before running the Go compiler."""
from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parent
EXPECTED = "f2aae91c7f08b76b2b5535061fba176973acaeaae757a340f3e4b4dc4d49aad7"


def prepare():
    target = ROOT / "web/vendor/model.tar.gz"
    if target.exists() and sha256(target.read_bytes()).hexdigest() == EXPECTED:
        return
    digest = sha256()
    with NamedTemporaryFile(dir=target.parent, delete=False) as out:
        tmp = Path(out.name)
    try:
        with tmp.open("wb") as dest:
            for i in range(11):
                block = (ROOT / "models" / f"vosk-en.part-{i:02d}").read_bytes()
                digest.update(block)
                dest.write(block)
        if digest.hexdigest() != EXPECTED:
            raise ValueError("Voice model integrity check failed. Restore the original models directory.")
        tmp.replace(target)
    finally:
        tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    prepare()
