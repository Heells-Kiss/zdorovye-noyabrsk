# Шаг 2: Инициализация проекта и дизайн-система

**Статус:** Завершён  
**Дата:** 2026-11-27

## Что сделано на этом шаге
1. Создана конфигурация проекта **Vite + React 19 + TypeScript**:
   - [`package.json`](../../package.json) — зависимости `react`, `react-dom`, `lucide-react`, сборка через `vite` и `tsc -b`.
   - [`tsconfig.json`](../../tsconfig.json) — строгая проверка типов (`strict: true`, `noUnusedLocals`, `noUnusedParameters`).
   - [`vite.config.ts`](../../vite.config.ts) и [`index.html`](../../index.html) — метаданные SEO под г. Ноябрьск, фавикон в стилистике бренда и подключение кириллических шрифтов `Cormorant Garamond` и `Manrope`.
2. Реализована дизайн-система в [`src/styles/tokens.css`](../../src/styles/tokens.css) и [`src/styles/global.css`](../../src/styles/global.css):
   - Цветовые токены концепции «Северный тёплый велнес»: тёплый алебастр `#FAF7F2`, кремовый `#F2ECE1`, хвойно-кедровый `#1B322C`, тёплая терракота `#C26D4A`, шалфейный `#6E8779`.
   - Стили кнопок, типографических уровней, контейнеров и доступного focus-контура (`:focus-visible`).
3. Сформирован типизированный слой данных [`src/data/centerData.ts`](../../src/data/centerData.ts):
   - Контакты центра (`CENTER_INFO`), 4 направления (`DIRECTIONS`), 17 позиций каталога услуг (`SERVICES`), 3 комплексные программы (`PROGRAMS`), 4 преимущества (`TRUST_POINTS`), отзывы (`REVIEWS`) и частые вопросы (`FAQS`).
