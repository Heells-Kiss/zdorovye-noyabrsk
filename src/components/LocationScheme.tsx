const YANDEX_MAP_EMBED_URL =
  'https://yandex.ru/map-widget/v1/?ll=75.464610%2C63.202677&z=17&pt=75.464610%2C63.202677%2Cpm2rdl';

export function LocationScheme() {
  return (
    <div className="location-scheme" aria-label="Яндекс Карта: г. Ноябрьск, ул. Советская, 93">
      <iframe
        src={YANDEX_MAP_EMBED_URL}
        title="Яндекс Карта — Центр Здоровья и Коррекции фигуры, г. Ноябрьск, ул. Советская, 93"
        loading="lazy"
        allowFullScreen
      />
    </div>
  );
}
