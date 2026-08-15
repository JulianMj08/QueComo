from PIL import Image, ImageEnhance
from pathlib import Path


def preprocess_invoice(image_path):

    image = Image.open(image_path)

    print("ORIGINAL:")
    print("Tamaño:", image.size)
    print("Modo:", image.mode)

    # Convertir a RGB
    image = image.convert("RGB")

    # Redimensionar
    max_width = 1600
    max_height = 2400

    width, height = image.size

    scale = min(
        max_width / width,
        max_height / height,
        1
    )

    if scale < 1:

        new_size = (
            int(width * scale),
            int(height * scale)
        )

        image = image.resize(
            new_size,
            Image.Resampling.LANCZOS
        )

    # Aumentar contraste
    image = ImageEnhance.Contrast(image).enhance(1.3)

    # Aumentar ligeramente la nitidez
    image = ImageEnhance.Sharpness(image).enhance(1.5)

    processed_path = Path(image_path).with_name(
        "processed_" + Path(image_path).name
    )

    image.save(
        processed_path,
        quality=90
    )

    print("PROCESADA:")
    print("Tamaño:", image.size)
    print("Ruta:", processed_path)

    return str(processed_path)