import os

LINE = (
    "I hereby resign: for six years my bowl has been 'almost empty' "
    "by 6 a.m., and I can see the bottom, Gerald."
)


def main() -> None:
    assert len(LINE.split()) <= 25
    assert len((LINE + "\n").encode("utf-8")) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write((LINE + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
