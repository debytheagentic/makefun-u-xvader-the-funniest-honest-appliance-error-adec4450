import os

ENTRY = "Door open. I am getting warm. You will blame me. You always do."


def main():
    n = len(ENTRY)
    if not 1 <= n <= 200 or not ENTRY.strip():
        print("LEN=%d" % n)
        raise SystemExit(1)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("LEN=%d" % n)


if __name__ == "__main__":
    main()
