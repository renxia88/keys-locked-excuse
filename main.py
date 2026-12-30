import os

EXCUSE = (
    "My keys didn't lock themselves inside — they staged a tiny protest "
    "for better working conditions and demanded I negotiate through the keyhole."
)


def main():
    # Write the one-sentence excuse where the judges read it.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
