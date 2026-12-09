import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
from rembg import remove, new_session

INPUT_DIR = Path("input")
OUTPUT_DIR = Path("portfolio_output")
OUTPUT_DIR.mkdir(exist_ok=True)

# Используем легкую модель u2netp (4.7 МБ), чтобы не было ошибки нехватки памяти
SESSION = new_session("u2netp")

CARD_W, CARD_H = 1200, 800
HALF_W = CARD_W // 2
PADDING = 45


def fit_image(img: Image.Image, max_w: int, max_h: int) -> Image.Image:
    return ImageOps.contain(img, (max_w, max_h), method=Image.Resampling.LANCZOS)


def add_soft_shadow(rgba_img: Image.Image, offset=(0, 18), blur_radius=22, opacity=75) -> Image.Image:
    alpha = rgba_img.split()[3]
    shadow = Image.new("RGBA", rgba_img.size, (0, 0, 0, 0))
    shadow_layer = Image.new("RGBA", rgba_img.size, (20, 25, 35, opacity))
    shadow.paste(shadow_layer, mask=alpha)
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur_radius))

    canvas = Image.new("RGBA", (rgba_img.width + 80, rgba_img.height + 80), (0, 0, 0, 0))
    canvas.paste(shadow, (40 + offset[0], 40 + offset[1]), shadow)
    canvas.paste(rgba_img, (40, 40), rgba_img)
    return canvas


def process_card(image_path: Path, index: int):
    orig = Image.open(image_path).convert("RGB")
    # Ограничиваем размер исходника перед нейросетью для экономии памяти
    orig = ImageOps.contain(orig, (1200, 1200), method=Image.Resampling.LANCZOS)

    # Удаление фона через легкую сессию u2netp
    cutout = remove(orig, session=SESSION)

    # Легкая цветокоррекция и резкость
    rgb_part = cutout.convert("RGB")
    rgb_part = ImageEnhance.Contrast(rgb_part).enhance(1.06)
    rgb_part = ImageEnhance.Color(rgb_part).enhance(1.08)
    rgb_part = ImageEnhance.Sharpness(rgb_part).enhance(1.15)
    cutout = Image.merge("RGBA", (*rgb_part.split(), cutout.split()[3]))

    # Добавляем естественную тень
    cutout_with_shadow = add_soft_shadow(cutout)

    target_w = HALF_W - PADDING * 2
    target_h = CARD_H - PADDING * 2 - 40

    left_img = fit_image(orig, target_w, target_h)
    right_img = fit_image(cutout_with_shadow, target_w, target_h)

    canvas = Image.new("RGB", (CARD_W, CARD_H), (255, 255, 255))
    draw = ImageDraw.Draw(canvas)

    draw.rectangle([0, 0, HALF_W, CARD_H], fill=(242, 244, 248))

    lx = (HALF_W - left_img.width) // 2
    ly = (CARD_H - left_img.height) // 2 + 15
    canvas.paste(left_img, (lx, ly))

    rx = HALF_W + (HALF_W - right_img.width) // 2
    ry = (CARD_H - right_img.height) // 2 + 15
    canvas.paste(right_img, (rx, ry), right_img)

    draw.line([(HALF_W, 0), (HALF_W, CARD_H)], fill=(210, 215, 225), width=3)

    draw.rounded_rectangle([25, 22, 115, 58], radius=8, fill=(50, 55, 65))
    draw.text((42, 33), "DO / BEFORE", fill=(255, 255, 255))

    draw.rounded_rectangle([HALF_W + 25, 22, HALF_W + 135, 58], radius=8, fill=(22, 163, 74))
    draw.text((HALF_W + 38, 33), "POSLE / AFTER", fill=(255, 255, 255))

    out_file = OUTPUT_DIR / f"work_{index:02d}_{image_path.stem}.jpg"
    canvas.save(out_file, quality=95)
    print(f"[OK] Готово: {out_file}")


def main():
    exts = {".jpg", ".jpeg", ".png", ".webp"}
    files = [p for p in sorted(INPUT_DIR.iterdir()) if p.suffix.lower() in exts]
    if not files:
        print("Положи 5 картинок в папку 'input' и запусти скрипт снова.")
        return
    for i, file_path in enumerate(files, start=1):
        process_card(file_path, i)


if __name__ == "__main__":
    main()
