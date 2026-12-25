import os
import tempfile

ENTRY = (
    "Five stars: in March I paid $168 for noise-cancelling headphones "
    "to silence my studio, and by December my landlord was communicating "
    "exclusively through eviction notices."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    os.chmod(output_dir, 0o755)
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(output_dir, "entry.txt"))
        os.chmod(os.path.join(output_dir, "entry.txt"), 0o644)
        os.chmod(output_dir, 0o755)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
