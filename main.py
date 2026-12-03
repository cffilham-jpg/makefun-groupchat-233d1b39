"""Write and validate the entrant's group chat name.
The verdict joins the entrant and judge as an awkward third chat member.
"""

import hashlib
import os
import tempfile
from pathlib import Path

TEXT = 'Me, You, and the Verdict'
CHAR_LIMIT = 140


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    for candidate in (Path("/output"), Path("out")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return Path(tempfile.mkdtemp(prefix="makefun-groupchat-233d1b39-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != TEXT:
        raise ValueError("entry.txt content differs from the chosen TEXT")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("entry.txt length must be between 1 and 140 characters")
    if text.endswith("\n"):
        raise ValueError("entry.txt has a forbidden trailing newline")
    if text != text.strip():
        raise ValueError("entry.txt has leading or trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(TEXT.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
