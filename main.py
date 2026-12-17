import os
import shutil

RECIPE = (
    "100g coarse coffee + 800g cold water (1:8) in jar; stir, steep 16h, "
    "paper-strain. Dilute 1:1 water. Secret: pre-wet 10 min, never "
    "squeeze filter - no bitter fines."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    target = os.path.join(out, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    assert written == RECIPE
    assert 1 <= len(written) <= 180 and written.strip()


if __name__ == "__main__":
    main()
