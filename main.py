from pathlib import Path
import shutil


def main() -> None:
    source = Path(__file__).resolve().with_name("entry-asset.png")
    destination = Path("/output/entry.png")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    except OSError:
        destination = Path(__file__).resolve().parent / "output" / "entry.png"
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    print(destination)


if __name__ == "__main__":
    main()
