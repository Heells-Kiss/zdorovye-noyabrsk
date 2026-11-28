# Шаг 22: Единый дизайн всех 15 карточек каталога «Услуги» ВК и обновление графики vk-design

## Что сделано
1. **Собраны и проверены исходные фото для всех 15 активных услуг ВК:**
   - Сохранены и выгружены в [`vk-design/assets/services/`](../../vk-design/assets/services/) 9 чистых живых фото с действующего каталога ВК (включая улыбающегося ребёнка в кедровой бочке, обёртывание ламинарией, медицинский детский массаж, массаж для беременных, грязелечение, аппарат `New turbo 8G`, моделирующий, общий и лимфодренажный массажи).
   - Сгенерированы и проверены по правилам `AGENTS.md` (без пластикового глянца, зеркал, артефактов рук и без текстовых плашек поверх фото) 5 чистых замен для проблемных карточек, плюс использовано чистое фото деталей SPA-кабинета для «Ручного массажа»:
     - [`vk-design/assets/service-underwater.jpg`](../../vk-design/assets/service-underwater.jpg) (*Подводный душ-массаж*)
     - [`vk-design/assets/service-cedar-adult.jpg`](../../vk-design/assets/service-cedar-adult.jpg) (*Кедровая фитобочка — взрослая, с видимым вырезом сверху и в стиле современного городского SPA*)
     - [`vk-design/assets/service-back-shvz.jpg`](../../vk-design/assets/service-back-shvz.jpg) (*Массаж спины + ШВЗ*)
     - [`vk-design/assets/service-anti-cellulite.jpg`](../../vk-design/assets/service-anti-cellulite.jpg) (*Антицеллюлитный массаж* — без розового фона и лупы)
     - [`vk-design/assets/service-lpg.jpg`](../../vk-design/assets/service-lpg.jpg) (*LPG-массаж*)
     - [`vk-design/assets/service-manual.jpg`](../../vk-design/assets/service-manual.jpg) (*Ручной массаж*)
2. **Создан единый шаблон `1080×1080` в [`vk-design/build_service_cards.py`](../../vk-design/build_service_cards.py):**
   - Все 15 карточек оформлены в одной сетке: сверху чистая фотография (`1080×676` с безопасной зоной в правом верхнем углу под иконку закладки ВК), снизу единая панель шампань (`#FBF6F1`) с бордюром `#B06B74`, категорией, тегом, крупным заголовком услуги шрифтом `Cormorant Garamond`, кратким подзаголовком и единым подвалом `ЦЗ · Центр Здоровья · ул. Советская, 93`.
   - Готовые файлы сохранены в [`vk-design/output/services/`](../../vk-design/output/services/) (`01-fitobochka-deti.png` … `15-ruchnoy-massazh.png`) + сводный превью-лист `00-all-15-cards-preview.png`.
3. **Обновлён базовый комплект [`vk-design/build_vk_kit.py`](../../vk-design/build_vk_kit.py):**
   - Убраны все устаревшие упоминания «Душа Шарко», обновлены цены (`LPG от 800 ₽`, `Подводный душ-массаж 1 900–2 200 ₽`, `Кедровая фитобочка 600 ₽`) и перерендерены все 12 базовых макетов в `vk-design/output/`.
