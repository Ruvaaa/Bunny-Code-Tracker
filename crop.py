from pathlib import Path

from PIL import Image


SPRITE_SETS = (
    (Path("assets/bunny/inline"), Path("assets/bunny/inline_cropped")),
    (Path("assets/bunny-black/black"), Path("assets/bunny-black/inline_cropped")),
    (Path("assets/bunny-brown/brown"), Path("assets/bunny-brown/inline_cropped")),
    (Path("assets/hedgehog"), Path("assets/hedgehog/inline_cropped")),
)
FRAME_SIZE = (28, 28)
PADDING = 1


for source_folder, output_folder in SPRITE_SETS:
    output_folder.mkdir(exist_ok=True)

    for image_path in source_folder.glob("*.png"):
        image = Image.open(image_path).convert("RGBA")

        if image.size != FRAME_SIZE:
            image = image.resize(FRAME_SIZE, Image.Resampling.NEAREST)

        bbox = image.getchannel("A").getbbox()
        if bbox is None:
            print(f"Skipped empty image: {image_path.name}")
            continue

        left, top, right, bottom = bbox
        left = max(0, left - PADDING)
        top = max(0, top - PADDING)
        right = min(image.width, right + PADDING)
        bottom = min(image.height, bottom + PADDING)

        cropped = image.crop((left, top, right, bottom))
        cropped.save(output_folder / image_path.name, "PNG")
        print(f"{image_path.name}: {image.size} -> {cropped.size}")

print("\nDone!")