import os
from PIL import Image, ImageDraw, ImageFont

# Настройки холста и палитры
WIDTH, HEIGHT = 1200, 800
BG_COLOR = (14, 22, 36)  # Темно-синий фон
GRID_COLOR = (26, 39, 60)  # Тонкая сетка
CODE_COLOR = (28, 43, 66)  # Фоновый код
TEXT_WHITE = (255, 255, 255)  # Белый текст
TEXT_GRAY = (176, 188, 204)  # Серый подзаголовок
ACCENT_BLUE = (46, 134, 222)  # Синий акцент тегов
TAG_BG = (17, 32, 54)  # Фон тегов
ACCENT_YELLOW = (245, 184, 0)  # Желтая полоса
TOP_BORDER = (30, 100, 180)  # Верхняя линия

LOGO_PATH = "logo.png"  # Имя вашего PNG-файла в этой же папке


def get_font(size, bold=False):
    font_paths = [
        "C:\\Windows\\Fonts\\arialbd.ttf" if bold else "C:\\Windows\\Fonts\\arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf"
    ]
    for path in font_paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_brand_logo(img, draw, x, y):
    logo_size = 54
    if os.path.exists(LOGO_PATH):
        try:
            logo = Image.open(LOGO_PATH).convert("RGBA")
            bbox = logo.getbbox()
            if bbox:
                logo = logo.crop(bbox)
            logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
            img.paste(logo, (x, y), logo)
        except Exception:
            draw.rounded_rectangle([x, y, x + logo_size, y + logo_size], radius=10, outline=TEXT_WHITE, width=3)
            draw.text((x + 10, y + 14), "OK", font=get_font(22, bold=True), fill=TEXT_WHITE)
    else:
        draw.rounded_rectangle([x, y, x + logo_size, y + logo_size], radius=10, outline=TEXT_WHITE, width=3)
        draw.text((x + 10, y + 14), "OK", font=get_font(22, bold=True), fill=TEXT_WHITE)

    font_brand = get_font(24, bold=True)
    draw.text((x + logo_size + 18, y + 14), "OKITSPHERE", font=font_brand, fill=TEXT_WHITE)


def create_cover(filename, title_lines, subtitle, tags, bg_code):
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, WIDTH, 6], fill=TOP_BORDER)

    step = 40
    for x in range(0, WIDTH, step):
        draw.line([(x, 6), (x, HEIGHT)], fill=GRID_COLOR, width=1)
    for y in range(0, HEIGHT, step):
        draw.line([(0, y), (WIDTH, y)], fill=GRID_COLOR, width=1)

    font_code = get_font(20, bold=False)
    code_y = 160
    for line in bg_code:
        draw.text((620, code_y), line, font=font_code, fill=CODE_COLOR)
        code_y += 32

    margin_x = 90
    draw_brand_logo(img, draw, margin_x, 75)

    font_title = get_font(66, bold=True)
    current_y = 200
    for line in title_lines:
        draw.text((margin_x, current_y), line, font=font_title, fill=TEXT_WHITE)
        current_y += 84

    current_y += 20
    font_sub = get_font(29, bold=False)
    draw.text((margin_x, current_y), subtitle, font=font_sub, fill=TEXT_GRAY)

    current_y += 80
    font_tag = get_font(24, bold=True)
    tag_x = margin_x
    for tag in tags:
        bbox = draw.textbbox((0, 0), tag, font=font_tag)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]

        pad_x, pad_y = 24, 14
        box_w = text_w + pad_x * 2
        box_h = text_h + pad_y * 2 + 4

        draw.rounded_rectangle(
            [tag_x, current_y, tag_x + box_w, current_y + box_h],
            radius=10,
            fill=TAG_BG,
            outline=ACCENT_BLUE,
            width=2
        )
        draw.text((tag_x + pad_x, current_y + pad_y - 2), tag, font=font_tag, fill=ACCENT_BLUE)
        tag_x += box_w + 20

    current_y += 105
    draw.rectangle([margin_x, current_y, margin_x + 120, current_y + 8], fill=ACCENT_YELLOW)

    img.save(filename, quality=95)
    print(f"Готово: {filename}")


kworks = [
    {
        "filename": "cover_1_web.png",
        "title_lines": ["РАЗРАБОТКА САЙТОВ", "ПОД КЛЮЧ"],
        "subtitle": "Быстрые и адаптивные лендинги • Чистый код",
        "tags": ["Python / Django", "HTML5 & CSS3", "JavaScript (ES6+)"],
        "bg_code": [
            "class LandingPage(View):",
            "    def get(self, request):",
            "        context = {'fast': True, 'responsive': True}",
            "        return render(request, 'index.html', context)",
            "",
            "    def deploy(self):",
            "        return optimize_assets(clean_code=True)"
        ]
    },
    {
        "filename": "cover_2_parsing.png",
        "title_lines": ["ПАРСИНГ ДАННЫХ", "И АВТОМАТИЗАЦИЯ"],
        "subtitle": "Сбор баз, мониторинг цен и боты для браузера",
        "tags": ["Python", "Playwright", "Selenium"],
        "bg_code": [
            "async def scrape_data(url):",
            "    async with async_playwright() as p:",
            "        browser = await p.chromium.launch()",
            "        page = await browser.new_page()",
            "        await page.goto(url)",
            "        data = await page.extract_all()",
            "        return export_to_excel(data)"
        ]
    },
    {
        "filename": "cover_3_photo.png",
        "title_lines": ["ОБРАБОТКА ФОТО", "И ФОТОМОНТАЖ"],
        "subtitle": "Удаление фона, ретушь и совмещение снимков",
        "tags": ["Удаление фона", "Фотомонтаж", "Для маркетплейсов"],
        "bg_code": [
            "def process_image(img_path):",
            "    image = Image.open(img_path)",
            "    clean_bg = remove_background(image, alpha=True)",
            "    final = composite_layers(clean_bg, lighting='soft')",
            "    return final.save('result_hd.png', quality=100)"
        ]
    }
]

if __name__ == "__main__":
    for kw in kworks:
        create_cover(
            kw["filename"],
            kw["title_lines"],
            kw["subtitle"],
            kw["tags"],
            kw["bg_code"]
        )
