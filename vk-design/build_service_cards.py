from __future__ import annotations

import struct
import subprocess
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS_DIR = ROOT / "assets"
TEMPLATES_DIR = ROOT / "templates" / "services"
OUTPUT_DIR = ROOT / "output" / "services"

TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]

BROWSER_PATH = next((p for p in EDGE_CANDIDATES if p.exists()), None)
if BROWSER_PATH is None:
    raise RuntimeError("Не найден Edge или Chrome для рендеринга карточек.")


@dataclass
class ServiceCardSpec:
    slug: str
    category: str
    title: str
    subtitle: str
    tag: str
    image_rel: str
    object_position: str = "center center"
    title_size: int = 62


CARDS: list[ServiceCardSpec] = [
    ServiceCardSpec(
        slug="01-fitobochka-deti",
        category="Водные и термопроцедуры",
        title="Кедровая фитобочка для детей",
        subtitle="Две фитобочки в центре · бережный режим и формат «1, 1+»",
        tag="Формат 1, 1+",
        image_rel="services/vk-01-cedar-kids.jpg",
        object_position="center 18%",
        title_size=56,
    ),
    ServiceCardSpec(
        slug="02-massazh-beremennym",
        category="Для будущих мам",
        title="Массаж для беременных",
        subtitle="Деликатное снятие нагрузки со спины, поясницы и ног",
        tag="По записи",
        image_rel="services/vk-02-pregnancy.jpg",
        object_position="center 22%",
        title_size=60,
    ),
    ServiceCardSpec(
        slug="03-detskiy-massazh",
        category="Детский приём",
        title="Медицинский массаж с 1 месяца",
        subtitle="Спокойный приём малышей с учётом возраста и показаний",
        tag="С 1 месяца",
        image_rel="services/vk-03-kids-medical.jpg",
        object_position="center 24%",
        title_size=56,
    ),
    ServiceCardSpec(
        slug="04-gryazelechenie",
        category="SPA и восстановление",
        title="Грязелечение",
        subtitle="Тёплые минеральные аппликации для прогрева и питания кожи",
        tag="SPA-уход",
        image_rel="services/vk-04-mud.jpg",
        object_position="center 35%",
        title_size=64,
    ),
    ServiceCardSpec(
        slug="05-obertyvanie-laminariya",
        category="SPA и обёртывания",
        title="Обёртывание ламинарией",
        subtitle="Цельные листовые водоросли для тонуса, питания и упругости",
        tag="Листовая ламинария",
        image_rel="services/vk-05-laminaria.jpg",
        object_position="center 30%",
        title_size=60,
    ),
    ServiceCardSpec(
        slug="06-anticellyulitnyy-massazh",
        category="Ручной массаж · коррекция",
        title="Антицеллюлитный массаж",
        subtitle="Прицельная ручная проработка зон и выравнивание рельефа",
        tag="Курсом выгоднее",
        image_rel="service-anti-cellulite.jpg",
        object_position="center 45%",
        title_size=60,
    ),
    ServiceCardSpec(
        slug="07-modeliruyushchiy-massazh",
        category="Ручной массаж · коррекция",
        title="Моделирующий массаж тела",
        subtitle="Корректирующая техника для контура талии, бёдер и тонуса",
        tag="Коррекция фигуры",
        image_rel="services/vk-07-modeling.jpg",
        object_position="center center",
        title_size=58,
    ),
    ServiceCardSpec(
        slug="08-obshchiy-massazh",
        category="Ручной массаж",
        title="Общий массаж всего тела",
        subtitle="Глубокое расслабление и восстановление мышц от шеи до стоп",
        tag="Все тело",
        image_rel="services/vk-08-general.jpg",
        object_position="center 30%",
        title_size=60,
    ),
    ServiceCardSpec(
        slug="09-massazh-spiny-shvz",
        category="Ручной массаж",
        title="Массаж спины + ШВЗ",
        subtitle="Проработка шейно-воротниковой зоны, плеч и поясницы",
        tag="Хит записи",
        image_rel="service-back-shvz.jpg",
        object_position="center 22%",
        title_size=62,
    ),
    ServiceCardSpec(
        slug="10-limfodrenazhnyy-massazh",
        category="Ручной массаж",
        title="Лимфодренажный массаж",
        subtitle="Снятие отёчности, застоя жидкости и тяжести в ногах",
        tag="Лёгкость и дренаж",
        image_rel="services/vk-10-lymph.jpg",
        object_position="center center",
        title_size=58,
    ),
    ServiceCardSpec(
        slug="11-apparatnyy-massazh",
        category="Аппаратная коррекция",
        title="Аппаратный массаж",
        subtitle="Вибромассаж, горячий вакуум, кавитация и RF-лифтинг",
        tag="4 методики",
        image_rel="services/vk-11-apparatus.jpg",
        object_position="center 30%",
        title_size=62,
    ),
    ServiceCardSpec(
        slug="12-lpg-massazh",
        category="Аппаратная коррекция",
        title="LPG-массаж",
        subtitle="Вакуумно-роликовая проработка объёмов и упругости кожи",
        tag="Абонементы",
        image_rel="service-lpg.jpg",
        object_position="center 25%",
        title_size=64,
    ),
    ServiceCardSpec(
        slug="13-podvodnyy-dush-massazh",
        category="Водные процедуры",
        title="Подводный душ-массаж",
        subtitle="Глубокий гидромассаж направленной водной струёй в тёплой ванне",
        tag="Гидромассаж",
        image_rel="service-underwater.jpg",
        object_position="center 45%",
        title_size=60,
    ),
    ServiceCardSpec(
        slug="14-kedrovaya-fitobochka",
        category="Водные и термопроцедуры",
        title="Кедровая фитобочка",
        subtitle="Мягкий травяной пар без нагрузки на сосуды головы · взрослая",
        tag="Взрослая бочка",
        image_rel="service-cedar-adult.jpg",
        object_position="center 35%",
        title_size=62,
    ),
    ServiceCardSpec(
        slug="15-ruchnoy-massazh",
        category="Ручной массаж",
        title="Ручной массаж",
        subtitle="Лечебные, оздоровительные и расслабляющие техники по зонам",
        tag="Подбор мастера",
        image_rel="service-manual.jpg",
        object_position="center 55%",
        title_size=64,
    ),
]


def card_html(spec: ServiceCardSpec) -> str:
    img_uri = (ASSETS_DIR / spec.image_rel).resolve().as_uri()
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="UTF-8" />
  <title>{spec.title}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      width: 1080px;
      height: 1080px;
      overflow: hidden;
      font-family: 'Manrope', 'Segoe UI', Arial, sans-serif;
      background: #FBF6F1;
      color: #2F211E;
      -webkit-font-smoothing: antialiased;
    }}
    .photo-wrap {{
      position: relative;
      width: 1080px;
      height: 676px;
      background: #EDE3DA;
      overflow: hidden;
    }}
    .photo-wrap img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: {spec.object_position};
      display: block;
      filter: saturate(0.94) contrast(1.03);
    }}
    .photo-wrap::after {{
      content: "";
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, rgba(47, 33, 30, 0.04) 65%, rgba(47, 33, 30, 0.14) 100%);
      pointer-events: none;
    }}
    .panel {{
      width: 1080px;
      height: 404px;
      background: #FBF6F1;
      border-top: 5px solid #B06B74;
      padding: 34px 54px 30px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}
    .top-meta {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }}
    .cat {{
      font-size: 22px;
      font-weight: 800;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      color: #B06B74;
    }}
    .pill {{
      padding: 7px 18px;
      border-radius: 6px;
      background: #F2E8DF;
      border: 1px solid rgba(47, 33, 30, 0.12);
      color: #2F211E;
      font-size: 20px;
      font-weight: 700;
      white-space: nowrap;
    }}
    .title-block {{
      margin-top: 6px;
    }}
    h1 {{
      font-family: 'Cormorant Garamond', Georgia, serif;
      font-size: {spec.title_size}px;
      font-weight: 700;
      line-height: 1.02;
      color: #2F211E;
      margin-bottom: 12px;
    }}
    .sub {{
      font-size: 26px;
      font-weight: 500;
      line-height: 1.32;
      color: #685550;
    }}
    .foot {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 18px;
      border-top: 1px solid rgba(47, 33, 30, 0.14);
      font-size: 22px;
      font-weight: 700;
      color: #685550;
    }}
    .brand {{
      display: flex;
      align-items: center;
      gap: 12px;
      color: #2F211E;
    }}
    .mark {{
      width: 34px;
      height: 34px;
      border-radius: 7px;
      background: #2F211E;
      color: #FBF6F1;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-family: 'Cormorant Garamond', Georgia, serif;
      font-size: 18px;
      font-weight: 700;
    }}
  </style>
</head>
<body>
  <div class="photo-wrap">
    <img src="{img_uri}" alt="" />
  </div>
  <div class="panel">
    <div>
      <div class="top-meta">
        <div class="cat">{spec.category}</div>
        <div class="pill">{spec.tag}</div>
      </div>
      <div class="title-block">
        <h1>{spec.title}</h1>
        <div class="sub">{spec.subtitle}</div>
      </div>
    </div>
    <div class="foot">
      <div class="brand">
        <span class="mark">ЦЗ</span>
        <span>Центр Здоровья · ул. Советская, 93</span>
      </div>
      <span style="color: #B06B74;">По записи</span>
    </div>
  </div>
</body>
</html>
"""


def preview_grid_html(specs: list[ServiceCardSpec]) -> str:
    cards_markup = "\n".join(
        f'<div class="cell"><img src="{(OUTPUT_DIR / f"{s.slug}.png").resolve().as_uri()}" alt="{s.title}" /><div class="label">{i+1}. {s.title}</div></div>'
        for i, s in enumerate(specs)
    )
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="UTF-8" />
  <title>Превью всех 15 карточек</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      width: 1600px;
      height: 1780px;
      background: #1B1817;
      color: #FBF6F1;
      font-family: 'Segoe UI', Arial, sans-serif;
      padding: 28px;
    }}
    h2 {{
      font-size: 26px;
      font-weight: 700;
      margin-bottom: 18px;
      color: #FBF6F1;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 18px;
    }}
    .cell {{
      background: #24201F;
      border-radius: 10px;
      padding: 8px;
      border: 1px solid rgba(251, 246, 241, 0.12);
    }}
    .cell img {{
      width: 100%;
      aspect-ratio: 1 / 1;
      object-fit: cover;
      border-radius: 6px;
      display: block;
    }}
    .label {{
      margin-top: 7px;
      font-size: 13px;
      color: #E7DBD2;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
  </style>
</head>
<body>
  <h2>Единая витрина раздела «Услуги» ВК — все 15 карточек (1080×1080)</h2>
  <div class="grid">
    {cards_markup}
  </div>
</body>
</html>
"""


def render_page(profile_dir: Path, html_path: Path, png_path: Path, width: int, height: int) -> None:
    cmd = [
        str(BROWSER_PATH),
        "--headless=new",
        "--disable-gpu",
        "--no-first-run",
        "--disable-extensions",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        "--virtual-time-budget=2500",
        f"--user-data-dir={profile_dir}",
        f"--window-size={width},{height}",
        f"--screenshot={png_path}",
        html_path.resolve().as_uri(),
    ]
    subprocess.run(cmd, check=True, timeout=25, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    header = png_path.read_bytes()[:24]
    actual_w, actual_h = struct.unpack(">II", header[16:24])
    print(f"{png_path.name}: {actual_w}x{actual_h}", flush=True)


def main() -> None:
    profile_dir = ROOT / ".edge-profile"
    profile_dir.mkdir(parents=True, exist_ok=True)
    for spec in CARDS:
        html_path = TEMPLATES_DIR / f"{spec.slug}.html"
        png_path = OUTPUT_DIR / f"{spec.slug}.png"
        html_path.write_text(card_html(spec), encoding="utf-8")
        render_page(profile_dir, html_path, png_path, 1080, 1080)

    grid_html = TEMPLATES_DIR / "00-all-15-cards-preview.html"
    grid_png = OUTPUT_DIR / "00-all-15-cards-preview.png"
    grid_html.write_text(preview_grid_html(CARDS), encoding="utf-8")
    render_page(profile_dir, grid_html, grid_png, 1600, 1780)


if __name__ == "__main__":
    main()
