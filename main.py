import os
# Entry validated: output is 1-140 chars, one line, deterministic.
import sys


def main() -> None:
    """
    Write the group chat name to entry.txt in the output directory.
    The name is for the chat between a person and the judge AI.
    """
    NAME = "Typing... right now. Seriously"
    content = NAME + "\n"

    # Validate
    if not (1 <= len(content) <= 140 and content.strip() and content.count('\n') == 1):
        raise ValueError("Invalid content")

    # Determine output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Primary output
    primary_path = os.path.join(output_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Mirror to /output if different (best effort)
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            mirror_path = "/output/entry.txt"
            with open(mirror_path, "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(f"{primary_path} {len(content)}")


if __name__ == "__main__":
    main()
