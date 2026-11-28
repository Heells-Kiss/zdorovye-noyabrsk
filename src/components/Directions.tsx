import { ArrowRight } from 'lucide-react';
import { DIRECTIONS, type ServiceCategoryId } from '../data/centerData';

interface DirectionsProps {
  onSelectDirection: (category: ServiceCategoryId) => void;
}

export function Directions({ onSelectDirection }: DirectionsProps) {
  return (
    <section id="directions" className="section section--cream">
      <div className="container">
        <div className="section-head-split">
          <h2 className="section-title">Четыре направления центра</h2>
          <p className="section-lead">
            Выберите нужный раздел, чтобы сразу перейти к ценам и списку процедур в прайсе.
          </p>
        </div>

        <div className="directions-list">
          {DIRECTIONS.map((dir) => (
            <button
              key={dir.id}
              type="button"
              className="direction-row"
              onClick={() => onSelectDirection(dir.id)}
            >
              <div>
                <div className="direction-row-top">
                  <span className="direction-num tabular">{dir.num}</span>
                  <h3 className="direction-row-title">{dir.title}</h3>
                </div>
                <p className="direction-row-desc" style={{ marginTop: 10 }}>
                  {dir.subtitle}
                </p>
              </div>

              <div className="direction-row-bottom">
                <span>{dir.countLabel}</span>
                <ArrowRight size={16} />
              </div>
            </button>
          ))}
        </div>
      </div>
    </section>
  );
}
