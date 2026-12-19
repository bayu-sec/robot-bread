from pathlib import Path
import shutil

def main():
    src = Path(__file__).resolve().parent / "robot-bread.jpg"
    out = Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)

if __name__ == "__main__":
    main()
