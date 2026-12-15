"""Write the Plausible Deniability retriever artwork to the make.fun output path."""

from pathlib import Path
import shutil


def main() -> None:
    source = Path(__file__).resolve().with_name("entry-asset.png")
    try:
        with source.open("rb") as asset:
            signature = asset.read(8)
        size = source.stat().st_size
    except OSError as error:
        raise SystemExit(f"Cannot read entry-asset.png: {error}") from error
    if signature != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("Invalid entry-asset.png: missing PNG signature")
    if size > 1_048_576:
        raise SystemExit(f"Invalid entry-asset.png: {size} bytes exceeds 1048576-byte limit")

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
