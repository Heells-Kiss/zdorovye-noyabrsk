import { MapPin, ArrowRight } from 'lucide-react';
import { CENTER_INFO } from '../data/centerData';

interface HeroProps {
  onOpenBooking: (preselectedService?: string) => void;
}

export function Hero({ onOpenBooking }: HeroProps) {
  return (
    <section id="top" className="hero">
      <div className="container hero-grid">
        <div>
          <div className="hero-location">
            <MapPin size={15} color="#B06B74" />
            <span>
              {CENTER_INFO.fullAddress} ({CENTER_INFO.addressDetails})
            </span>
          </div>

          <h1 className="display-title hero-title">
            Массаж, подводный душ-массаж и кедровые фитобочки в Ноябрьске
          </h1>

          <p className="hero-lead">
            В Центре Здоровья и Коррекции фигуры принимаем взрослых, будущих мам и детей с 1 месяца
            по предварительной записи. Основные направления — ручной массаж, подводный душ-массаж и
            две кедровые фитобочки (для взрослых и детей), а также аппаратная коррекция и SPA-уход.
          </p>

          <div className="hero-actions">
            <button type="button" className="btn btn--primary" onClick={() => onOpenBooking()}>
              Записаться на приём
            </button>
            <a href="#services" className="btn btn--secondary">
              <span>Посмотреть прайс</span>
              <ArrowRight size={16} />
            </a>
          </div>

          <div className="hero-facts">
            <span>
              <strong>от 600 ₽</strong> за процедуру
            </span>
            <span>
              <strong>{CENTER_INFO.rating} из 5</strong> на 2ГИС
            </span>
            <span>
              Тел.{' '}
              <a href={CENTER_INFO.phones[0].href} className="tabular" style={{ fontWeight: 700 }}>
                {CENTER_INFO.phones[0].display}
              </a>
            </span>
          </div>
        </div>

        <figure className="hero-figure">
          <div className="hero-frame">
            <img
              src="./images/hero-wellness.jpg"
              alt="Кабинет Центра Здоровья и Коррекции фигуры в Ноябрьске"
            />
          </div>
          <figcaption className="hero-caption">
            <span>Кабинеты ручного массажа, гидромассажа, кедровых фитобочек и LPG</span>
            <a href="#programs" style={{ color: '#B06B74', fontWeight: 700 }}>
              Абонементы →
            </a>
          </figcaption>
        </figure>
      </div>
    </section>
  );
}
