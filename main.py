import os

LINE = (
    "I need one more dependency to audit the 1,000 I already installed: "
    "it found 47 vulnerabilities, three maintainers who vanished in 2019, and one "
    "urgent fix — install its tiny helper."
)


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
