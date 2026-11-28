from __future__ import annotations

import struct
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATES_DIR = ROOT / "templates"
OUTPUT_DIR = ROOT / "output"
ASSETS_DIR = ROOT / "assets"

TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]

BROWSER_PATH = next((p for p in EDGE_CANDIDATES if p.exists()), None)
if BROWSER_PATH is None:
    raise RuntimeError("Не найден Edge или Chrome для рендеринга макетов ВК.")

BASE_CSS = """
  * { box-sizing: border-box; margin: 0; padding: 0; }
  :root {
    --champagne: #FBF6F1;
    --cashmere: #F2E8DF;
    --chocolate: #2F211E;
    --espresso: #221715;
    --taupe: #685550;
    --rose: #B06B74;
    --rose-soft: #F4E4E6;
    --bronze: #C9A18B;
    --serif: 'Cormorant Garamond', Georgia, 'Times New Roman', serif;
    --sans: 'Manrope', 'Segoe UI', Arial, sans-serif;
  }
  html, body {
    width: 100%;
    height: 100%;
    overflow: hidden;
    font-family: var(--sans);
    color: var(--chocolate);
    background: var(--champagne);
    -webkit-font-smoothing: antialiased;
  }
"""


def wrap_html(title: str, width: int, height: int, extra_css: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="UTF-8" />
  <title>{title}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Manrope:wght@500;600;700&display=swap" rel="stylesheet" />
  <style>
    {BASE_CSS}
    body {{ width: {width}px; height: {height}px; position: relative; }}
    {extra_css}
  </style>
</head>
<body>
{body}
</body>
</html>
"""


def hero_photo_uri(filename: str) -> str:
    return (ASSETS_DIR / filename).resolve().as_uri()


def make_templates() -> list[tuple[str, int, int, str]]:
    hero_uri = hero_photo_uri("hero-wellness.jpg")
    body_uri = hero_photo_uri("body-care.jpg")

    items: list[tuple[str, int, int, str]] = []

    # 1. Аватар 1000x1000
    items.append((
        "01-avatar-1000x1000",
        1000,
        1000,
        wrap_html(
            "Аватар ВК",
            1000,
            1000,
            """
            body {
              background: var(--chocolate);
              display: flex;
              align-items: center;
              justify-content: center;
            }
            .circle-outer {
              width: 780px;
              height: 780px;
              border-radius: 50%;
              border: 3px solid rgba(201, 161, 139, 0.55);
              display: flex;
              align-items: center;
              justify-content: center;
              padding: 26px;
            }
            .circle-inner {
              width: 100%;
              height: 100%;
              border-radius: 50%;
              border: 1px solid rgba(251, 246, 241, 0.18);
              display: flex;
              flex-direction: column;
              align-items: center;
              justify-content: center;
              text-align: center;
              gap: 20px;
            }
            .monogram {
              font-family: var(--serif);
              font-size: 270px;
              font-weight: 700;
              line-height: 0.9;
              color: var(--champagne);
              letter-spacing: 0.02em;
            }
            .divider {
              width: 140px;
              height: 2px;
              background: var(--rose);
            }
            .title {
              font-size: 32px;
              font-weight: 700;
              letter-spacing: 0.22em;
              text-transform: uppercase;
              color: var(--champagne);
            }
            .city {
              font-size: 24px;
              font-weight: 600;
              letter-spacing: 0.18em;
              text-transform: uppercase;
              color: var(--bronze);
            }
            """,
            """
            <div class="circle-outer">
              <div class="circle-inner">
                <div class="monogram">ЦЗ</div>
                <div class="divider"></div>
                <div class="title">Центр Здоровья</div>
                <div class="city">Ноябрьск</div>
              </div>
            </div>
            """,
        ),
    ))

    # 2. Десктопная обложка 1920x768 (учёт безопасных зон ВК)
    items.append((
        "02-cover-desktop-1920x768",
        1920,
        768,
        wrap_html(
            "Обложка ВК десктоп",
            1920,
            768,
            f"""
            body {{
              background: var(--champagne);
            }}
            .bg-photo {{
              position: absolute;
              inset: 0;
              width: 100%;
              height: 100%;
              object-fit: cover;
              object-position: right center;
            }}
            .scrim {{
              position: absolute;
              inset: 0;
              background: linear-gradient(
                90deg,
                rgba(251, 246, 241, 0.98) 0%,
                rgba(251, 246, 241, 0.94) 44%,
                rgba(251, 246, 241, 0.58) 64%,
                rgba(251, 246, 241, 0.05) 100%
              );
            }}
            .safe-content {{
              position: relative;
              z-index: 2;
              width: 1120px;
              height: 100%;
              padding: 84px 60px 140px 110px;
              display: flex;
              flex-direction: column;
              justify-content: space-between;
            }}
            .brand-row {{
              display: flex;
              align-items: center;
              gap: 18px;
            }}
            .mark {{
              width: 56px;
              height: 56px;
              border-radius: 10px;
              background: var(--chocolate);
              color: var(--champagne);
              font-family: var(--serif);
              font-size: 28px;
              font-weight: 700;
              display: flex;
              align-items: center;
              justify-content: center;
            }}
            .brand-label {{
              font-size: 20px;
              font-weight: 700;
              color: var(--chocolate);
            }}
            .brand-sub {{
              font-size: 16px;
              color: var(--taupe);
            }}
            h1 {{
              font-family: var(--serif);
              font-size: 74px;
              font-weight: 700;
              line-height: 1.03;
              color: var(--chocolate);
              margin-bottom: 18px;
            }}
            .services-line {{
              font-size: 24px;
              font-weight: 500;
              color: var(--taupe);
              line-height: 1.4;
            }}
            .meta-bar {{
              display: flex;
              align-items: center;
              gap: 28px;
              padding-top: 22px;
              border-top: 2px solid rgba(47, 33, 30, 0.14);
              font-size: 21px;
              font-weight: 700;
              color: var(--chocolate);
            }}
            .pill-rose {{
              padding: 10px 22px;
              border-radius: 8px;
              background: var(--rose);
              color: #ffffff;
            }}
            """,
            f"""
            <img class="bg-photo" src="{hero_uri}" alt="" />
            <div class="scrim"></div>
            <div class="safe-content">
              <div class="brand-row">
                <div class="mark">ЦЗ</div>
                <div>
                  <div class="brand-label">Центр Здоровья и Коррекции фигуры</div>
                  <div class="brand-sub">Ноябрьск · для взрослых и детей с 1 месяца</div>
                </div>
              </div>
              <div>
                <h1>Массаж, подводный душ-массаж и кедровые фитобочки</h1>
                <div class="services-line">
                  Ручной и детский массаж · Для беременных · Подводный душ-массаж · Две фитобочки · LPG
                </div>
              </div>
              <div class="meta-bar">
                <span class="pill-rose">+7 (3496) 30-07-88</span>
                <span>ул. Советская, 93 (цоколь, рядом с ТК «Север»)</span>
              </div>
            </div>
            """,
        ),
    ))

    # 3. Живая мобильная обложка 1080x1920 (безопасный центр 280..1440)
    items.append((
        "03-cover-mobile-1080x1920",
        1080,
        1920,
        wrap_html(
            "Мобильная обложка ВК",
            1080,
            1920,
            f"""
            body {{
              background: var(--chocolate);
              color: var(--champagne);
            }}
            .photo-top {{
              position: absolute;
              top: 0;
              left: 0;
              width: 100%;
              height: 980px;
              object-fit: cover;
            }}
            .fade {{
              position: absolute;
              inset: 0;
              background: linear-gradient(
                180deg,
                rgba(34, 23, 21, 0.78) 0%,
                rgba(47, 33, 30, 0.48) 28%,
                rgba(47, 33, 30, 0.94) 48%,
                rgba(34, 23, 21, 1) 66%
              );
            }}
            .safe {{
              position: relative;
              z-index: 2;
              height: 100%;
              padding: 310px 84px 440px;
              display: flex;
              flex-direction: column;
              justify-content: space-between;
            }}
            .top-tag {{
              display: inline-flex;
              align-items: center;
              gap: 16px;
            }}
            .mark {{
              width: 64px;
              height: 64px;
              border-radius: 10px;
              background: var(--rose);
              color: #ffffff;
              font-family: var(--serif);
              font-size: 32px;
              font-weight: 700;
              display: flex;
              align-items: center;
              justify-content: center;
            }}
            .city-label {{
              font-size: 27px;
              font-weight: 700;
              color: var(--champagne);
              text-shadow: 0 2px 12px rgba(0, 0, 0, 0.45);
            }}
            h1 {{
              font-family: var(--serif);
              font-size: 92px;
              font-weight: 700;
              line-height: 1.02;
              color: var(--champagne);
              margin-bottom: 24px;
            }}
            .lead {{
              font-size: 32px;
              line-height: 1.4;
              color: rgba(251, 246, 241, 0.86);
            }}
            .list {{
              border-top: 1px solid rgba(251, 246, 241, 0.22);
            }}
            .list-item {{
              padding: 24px 0;
              border-bottom: 1px solid rgba(251, 246, 241, 0.16);
              display: flex;
              justify-content: space-between;
              font-size: 30px;
              font-weight: 600;
            }}
            .list-price {{
              color: var(--bronze);
              font-weight: 700;
            }}
            .footer-box {{
              padding: 28px 34px;
              border-radius: 14px;
              background: rgba(251, 246, 241, 0.08);
              border: 1px solid rgba(201, 161, 139, 0.4);
              font-size: 28px;
              line-height: 1.45;
            }}
            .footer-phone {{
              font-size: 36px;
              font-weight: 700;
              color: var(--bronze);
              margin-top: 6px;
            }}
            """,
            f"""
            <img class="photo-top" src="{hero_uri}" alt="" />
            <div class="fade"></div>
            <div class="safe">
              <div class="top-tag">
                <div class="mark">ЦЗ</div>
                <div class="city-label">Ноябрьск · ул. Советская, 93</div>
              </div>

              <div>
                <h1>Центр Здоровья и Коррекции фигуры</h1>
                <div class="lead">Уютные кабинеты, комплексные абонементы и приём с 1 месяца.</div>
              </div>

              <div class="list">
                <div class="list-item"><span>Кедровая фитобочка (1, 1+)</span><span class="list-price">600 ₽</span></div>
                <div class="list-item"><span>Подводный душ-массаж</span><span class="list-price">1 900–2 200 ₽</span></div>
                <div class="list-item"><span>LPG-массаж и аппараты</span><span class="list-price">от 800 ₽</span></div>
                <div class="list-item"><span>Ручной, детский и для мам</span><span class="list-price">от 1 000 ₽</span></div>
              </div>

              <div class="footer-box">
                <div>Цокольный этаж, рядом с ТК «Север»</div>
                <div class="footer-phone">+7 (3496) 30-07-88</div>
              </div>
            </div>
            """,
        ),
    ))

    # 4-7. Плитки меню ВК 752x512 (соотношение 376x256 x2 для высокой чёткости)
    menu_cards = [
        ("04-menu-booking-752x512", "#B06B74", "#FFFFFF", "rgba(255,255,255,0.86)", "01", "Записаться", "Подберём удобное время и курс"),
        ("05-menu-price-752x512", "#2F211E", "#FBF6F1", "#C9A18B", "02", "Услуги и прайс", "Массаж, гидромассаж, бочка от 600 ₽"),
        ("06-menu-programs-752x512", "#F2E8DF", "#2F211E", "#685550", "03", "Абонементы", "Комплексные программы со скидкой"),
        ("07-menu-address-752x512", "#FBF6F1", "#2F211E", "#685550", "04", "Как найти", "ул. Советская, 93 · у ТК «Север»"),
    ]
    for fname, bg, fg, sub_color, num, title, subtitle in menu_cards:
        border_col = "rgba(47, 33, 30, 0.16)" if bg in ("#F2E8DF", "#FBF6F1") else "rgba(255, 255, 255, 0.22)"
        items.append((
            fname,
            752,
            512,
            wrap_html(
                title,
                752,
                512,
                f"""
                body {{
                  background: {bg};
                  color: {fg};
                  padding: 44px 48px;
                  display: flex;
                  flex-direction: column;
                  justify-content: space-between;
                }}
                .frame {{
                  position: absolute;
                  inset: 22px;
                  border: 1.5px solid {border_col};
                  border-radius: 14px;
                  pointer-events: none;
                }}
                .top {{
                  display: flex;
                  justify-content: space-between;
                  align-items: center;
                  font-size: 24px;
                  font-weight: 700;
                  color: {sub_color};
                }}
                .num {{
                  font-family: var(--serif);
                  font-size: 38px;
                }}
                .title {{
                  font-family: var(--serif);
                  font-size: 74px;
                  font-weight: 700;
                  line-height: 1.02;
                  margin-bottom: 14px;
                }}
                .sub {{
                  font-size: 26px;
                  font-weight: 600;
                  color: {sub_color};
                }}
                """,
                f"""
                <div class="frame"></div>
                <div class="top">
                  <span>ЦЗ · Ноябрьск</span>
                  <span class="num">{num}</span>
                </div>
                <div>
                  <div class="title">{title}</div>
                  <div class="sub">{subtitle}</div>
                </div>
                """,
            ),
        ))

    # 8. Шаблон поста для ленты ВК 1080x1080
    items.append((
        "08-post-template-promo-1080x1080",
        1080,
        1080,
        wrap_html(
            "Шаблон поста ВК",
            1080,
            1080,
            f"""
            body {{
              background: var(--champagne);
              padding: 58px;
              display: flex;
              flex-direction: column;
              justify-content: space-between;
            }}
            .top-bar {{
              display: flex;
              justify-content: space-between;
              align-items: center;
              padding-bottom: 24px;
              border-bottom: 2px solid rgba(47, 33, 30, 0.14);
            }}
            .brand {{
              display: flex;
              align-items: center;
              gap: 14px;
              font-size: 22px;
              font-weight: 700;
            }}
            .mark {{
              width: 46px;
              height: 46px;
              border-radius: 8px;
              background: var(--chocolate);
              color: var(--champagne);
              font-family: var(--serif);
              font-size: 24px;
              display: flex;
              align-items: center;
              justify-content: center;
            }}
            .tag {{
              padding: 8px 18px;
              border-radius: 6px;
              background: var(--rose-soft);
              color: var(--rose);
              font-size: 20px;
              font-weight: 700;
            }}
            .middle {{
              display: grid;
              grid-template-columns: 1.08fr 0.92fr;
              gap: 36px;
              align-items: center;
              margin-block: 24px;
            }}
            h2 {{
              font-family: var(--serif);
              font-size: 66px;
              font-weight: 700;
              line-height: 1.04;
              margin-bottom: 20px;
            }}
            .steps {{
              display: flex;
              flex-direction: column;
              gap: 14px;
              font-size: 24px;
              color: var(--taupe);
            }}
            .steps strong {{
              color: var(--chocolate);
            }}
            .photo-box {{
              border-radius: 16px;
              overflow: hidden;
              height: 520px;
              border: 1px solid rgba(47, 33, 30, 0.14);
            }}
            .photo-box img {{
              width: 100%;
              height: 100%;
              object-fit: cover;
            }}
            .bottom-bar {{
              padding: 24px 30px;
              border-radius: 12px;
              background: var(--chocolate);
              color: var(--champagne);
              display: flex;
              justify-content: space-between;
              align-items: center;
              font-size: 22px;
              font-weight: 600;
            }}
            .bottom-phone {{
              color: var(--bronze);
              font-size: 26px;
              font-weight: 700;
            }}
            """,
            f"""
            <div class="top-bar">
              <div class="brand">
                <div class="mark">ЦЗ</div>
                <span>Центр Здоровья · Ноябрьск</span>
              </div>
              <div class="tag">Комплексный курс</div>
            </div>
            <div class="middle">
              <div>
                <h2>Кедровая бочка + SPA-уход</h2>
                <div class="steps">
                  <div><strong>1.</strong> Кедровая фитобочка (15–20 мин)</div>
                  <div><strong>2.</strong> Скрабирование всего тела</div>
                  <div><strong>3.</strong> Обёртывание ламинарией или шоколадом</div>
                </div>
              </div>
              <div class="photo-box">
                <img src="{body_uri}" alt="" />
              </div>
            </div>
            <div class="bottom-bar">
              <span>ул. Советская, 93 (рядом с ТК «Север»)</span>
              <span class="bottom-phone">+7 (3496) 30-07-88</span>
            </div>
            """,
        ),
    ))

    # 9. Карточка товара/услуги ВК 1080x1080 (без старого «деревенского» фото)
    items.append((
        "09-service-card-1080x1080",
        1080,
        1080,
        wrap_html(
            "Карточка услуги ВК",
            1080,
            1080,
            """
            body {
              background: var(--chocolate);
              color: var(--champagne);
              padding: 64px;
              display: flex;
              flex-direction: column;
              justify-content: space-between;
            }
            .top-row {
              display: flex;
              justify-content: space-between;
              align-items: center;
              padding-bottom: 24px;
              border-bottom: 1px solid rgba(251, 246, 241, 0.18);
            }
            .cat {
              font-size: 22px;
              font-weight: 700;
              color: var(--bronze);
            }
            .tag {
              padding: 8px 18px;
              border-radius: 6px;
              background: var(--rose);
              color: #ffffff;
              font-size: 20px;
              font-weight: 700;
            }
            h2 {
              font-family: var(--serif);
              font-size: 76px;
              font-weight: 700;
              line-height: 1.04;
              margin-bottom: 20px;
            }
            .desc {
              font-size: 26px;
              color: rgba(251, 246, 241, 0.82);
              line-height: 1.45;
              margin-bottom: 36px;
            }
            .items {
              border-top: 1px solid rgba(251, 246, 241, 0.22);
            }
            .item-row {
              display: flex;
              justify-content: space-between;
              align-items: center;
              padding: 24px 0;
              border-bottom: 1px solid rgba(251, 246, 241, 0.14);
              font-size: 28px;
            }
            .item-price {
              color: var(--bronze);
              font-weight: 700;
            }
            .foot {
              display: flex;
              justify-content: space-between;
              align-items: center;
              padding: 24px 30px;
              border-radius: 12px;
              background: var(--champagne);
              color: var(--chocolate);
              font-size: 23px;
              font-weight: 700;
            }
            """,
            """
            <div class="top-row">
              <div class="cat">Водные и термопроцедуры · ЦЗ Ноябрьск</div>
              <div class="tag">Тонус и тепло</div>
            </div>
            <div>
              <h2>Водные процедуры и фитобочки</h2>
              <div class="desc">Прогрев в двух кедровых фитобочках (взрослая и детская / 1, 1+) и подводный душ-массаж в тёплой ванне.</div>
              <div class="items">
                <div class="item-row"><span>Кедровая фитобочка</span><span class="item-price">600 ₽</span></div>
                <div class="item-row"><span>Подводный душ-массаж</span><span class="item-price">1 900–2 200 ₽</span></div>
                <div class="item-row"><span>Обёртывание ламинарией</span><span class="item-price">2 500 ₽</span></div>
              </div>
            </div>
            <div class="foot">
              <span>ул. Советская, 93 (цоколь, у ТК «Север»)</span>
              <span style="color:#B06B74;">+7 (3496) 30-07-88</span>
            </div>
            """,
        ),
    ))

    # 10. Шаблон поста «Свободные окошки на неделю» 1080x1080
    items.append((
        "10-post-template-windows-1080x1080",
        1080,
        1080,
        wrap_html(
            "Свободные окна ВК",
            1080,
            1080,
            f"""
            body {{
              background: var(--chocolate);
              color: var(--champagne);
              padding: 64px;
              display: flex;
              flex-direction: column;
              justify-content: space-between;
            }}
            .head {{
              display: flex;
              justify-content: space-between;
              align-items: center;
              padding-bottom: 24px;
              border-bottom: 1px solid rgba(251, 246, 241, 0.18);
            }}
            .brand {{
              display: flex;
              align-items: center;
              gap: 14px;
              font-size: 22px;
              font-weight: 700;
            }}
            .mark {{
              width: 48px;
              height: 48px;
              border-radius: 8px;
              background: var(--rose);
              color: #ffffff;
              font-family: var(--serif);
              font-size: 24px;
              display: flex;
              align-items: center;
              justify-content: center;
            }}
            .badge {{
              font-size: 20px;
              font-weight: 700;
              color: var(--bronze);
            }}
            h2 {{
              font-family: var(--serif);
              font-size: 76px;
              font-weight: 700;
              line-height: 1.02;
              margin-bottom: 18px;
            }}
            .sub {{
              font-size: 25px;
              color: rgba(251, 246, 241, 0.78);
              margin-bottom: 28px;
            }}
            .slots {{
              border-top: 1px solid rgba(251, 246, 241, 0.22);
            }}
            .slot {{
              display: flex;
              justify-content: space-between;
              align-items: center;
              padding: 24px 0;
              border-bottom: 1px solid rgba(251, 246, 241, 0.14);
              font-size: 28px;
            }}
            .day {{
              font-weight: 700;
            }}
            .time {{
              color: var(--bronze);
              font-weight: 700;
            }}
            .foot {{
              display: flex;
              justify-content: space-between;
              align-items: center;
              padding: 24px 30px;
              border-radius: 12px;
              background: rgba(251, 246, 241, 0.08);
              border: 1px solid rgba(201, 161, 139, 0.35);
              font-size: 23px;
            }}
            """,
            """
            <div class="head">
              <div class="brand">
                <div class="mark">ЦЗ</div>
                <span>Центр Здоровья · Ноябрьск</span>
              </div>
              <div class="badge">Актуальная запись</div>
            </div>
            <div>
              <h2>Свободные окошки на этой неделе</h2>
              <div class="sub">Можно записаться на ручной массаж, подводный душ-массаж, LPG или в кедровую бочку.</div>
              <div class="slots">
                <div class="slot"><span class="day">Вторник / Четверг</span><span class="time">11:30 · 15:00 · 18:30</span></div>
                <div class="slot"><span class="day">Среда / Пятница</span><span class="time">10:00 · 13:30 · 17:00</span></div>
                <div class="slot"><span class="day">Суббота</span><span class="time">11:00 · 14:00 · 16:30</span></div>
              </div>
            </div>
            <div class="foot">
              <span>Напишите в сообщения группы или звоните</span>
              <span style="color:#C9A18B;font-weight:700;">+7 (3496) 30-07-88</span>
            </div>
            """,
        ),
    ))

    # 11. Карточка услуги «Аппаратная коррекция» 1080x1080
    items.append((
        "11-service-card-hardware-1080x1080",
        1080,
        1080,
        wrap_html(
            "Аппаратная коррекция ВК",
            1080,
            1080,
            f"""
            body {{
              background: var(--cashmere);
            }}
            .photo {{
              width: 100%;
              height: 600px;
              object-fit: cover;
              display: block;
            }}
            .panel {{
              padding: 44px 58px;
              height: 480px;
              display: flex;
              flex-direction: column;
              justify-content: space-between;
              background: var(--champagne);
              border-top: 3px solid var(--rose);
            }}
            .cat {{
              font-size: 21px;
              font-weight: 700;
              color: var(--rose);
              margin-bottom: 10px;
            }}
            h2 {{
              font-family: var(--serif);
              font-size: 60px;
              font-weight: 700;
              line-height: 1.05;
              margin-bottom: 12px;
            }}
            .desc {{
              font-size: 24px;
              color: var(--taupe);
              line-height: 1.4;
            }}
            .foot {{
              display: flex;
              justify-content: space-between;
              align-items: center;
              padding-top: 20px;
              border-top: 1px solid rgba(47, 33, 30, 0.14);
            }}
            .price {{
              font-size: 38px;
              font-weight: 700;
              color: var(--chocolate);
            }}
            .addr {{
              font-size: 22px;
              font-weight: 600;
              color: var(--taupe);
            }}
            """,
            f"""
            <img class="photo" src="{hero_uri}" alt="" />
            <div class="panel">
              <div>
                <div class="cat">Аппаратная коррекция · ЦЗ Ноябрьск</div>
                <h2>LPG, RF-лифтинг и кавитация</h2>
                <div class="desc">Для уменьшения объёмов, тонуса кожи и лимфодренажа. Доступны абонементы.</div>
              </div>
              <div class="foot">
                <div class="price">от 800 ₽ / сеанс</div>
                <div class="addr">Советская, 93 · +7 (3496) 30-07-88</div>
              </div>
            </div>
            """,
        ),
    ))

    # 12. Карточка услуги «Ручной и детский массаж» 1080x1080
    items.append((
        "12-service-card-massage-1080x1080",
        1080,
        1080,
        wrap_html(
            "Ручной и детский массаж ВК",
            1080,
            1080,
            f"""
            body {{
              background: var(--cashmere);
            }}
            .photo {{
              width: 100%;
              height: 600px;
              object-fit: cover;
              display: block;
            }}
            .panel {{
              padding: 44px 58px;
              height: 480px;
              display: flex;
              flex-direction: column;
              justify-content: space-between;
              background: var(--champagne);
              border-top: 3px solid var(--rose);
            }}
            .cat {{
              font-size: 21px;
              font-weight: 700;
              color: var(--rose);
              margin-bottom: 10px;
            }}
            h2 {{
              font-family: var(--serif);
              font-size: 60px;
              font-weight: 700;
              line-height: 1.05;
              margin-bottom: 12px;
            }}
            .desc {{
              font-size: 24px;
              color: var(--taupe);
              line-height: 1.4;
            }}
            .foot {{
              display: flex;
              justify-content: space-between;
              align-items: center;
              padding-top: 20px;
              border-top: 1px solid rgba(47, 33, 30, 0.14);
            }}
            .price {{
              font-size: 36px;
              font-weight: 700;
              color: var(--chocolate);
            }}
            .addr {{
              font-size: 22px;
              font-weight: 600;
              color: var(--taupe);
            }}
            """,
            f"""
            <img class="photo" src="{body_uri}" alt="" />
            <div class="panel">
              <div>
                <div class="cat">Ручной массаж · ЦЗ Ноябрьск</div>
                <h2>Взрослый и детский с 1 месяца</h2>
                <div class="desc">Лечебный, лимфодренажный, антицеллюлитный, спортивный и релакс.</div>
              </div>
              <div class="foot">
                <div class="price">По записи</div>
                <div class="addr">Советская, 93 · +7 (3496) 30-07-88</div>
              </div>
            </div>
            """,
        ),
    ))

    return items


def render_all() -> None:
    profile_dir = ROOT / ".edge-profile"
    profile_dir.mkdir(parents=True, exist_ok=True)
    templates = make_templates()
    for name, width, height, html in templates:
        html_path = TEMPLATES_DIR / f"{name}.html"
        png_path = OUTPUT_DIR / f"{name}.png"
        html_path.write_text(html, encoding="utf-8")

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
        subprocess.run(cmd, check=True, timeout=20, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        header = png_path.read_bytes()[:24]
        actual_w, actual_h = struct.unpack(">II", header[16:24])
        print(f"{png_path.name}: {actual_w}x{actual_h} (expected {width}x{height})", flush=True)


if __name__ == "__main__":
    render_all()
