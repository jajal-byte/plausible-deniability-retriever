from pathlib import Path

from PIL import Image


SOURCE = Path(__file__).with_name("asset-source.png")
DESTINATION = Path(__file__).with_name("entry-asset.png")
LIMIT = 1024 * 1024


def main() -> None:
    with Image.open(SOURCE) as source:
        image = source.convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS)

    image.save(DESTINATION, format="PNG", optimize=True, compress_level=9)
    if DESTINATION.stat().st_size > LIMIT:
        for colors in (256, 192, 160, 128, 96, 64):
            palette = image.quantize(colors=colors, method=Image.Quantize.FASTOCTREE)
            palette.save(DESTINATION, format="PNG", optimize=True, compress_level=9)
            if DESTINATION.stat().st_size <= LIMIT:
                break

    with Image.open(DESTINATION) as result:
        if result.size != (1024, 1024):
            raise RuntimeError(f"Unexpected output dimensions: {result.size}")
    size = DESTINATION.stat().st_size
    if size > LIMIT:
        raise RuntimeError(f"Output is too large: {size} bytes (limit {LIMIT})")
    print(f"Wrote {DESTINATION.name}: 1024x1024, {size} bytes")


if __name__ == "__main__":
    main()
