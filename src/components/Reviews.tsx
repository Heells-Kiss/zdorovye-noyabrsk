import { Star, ExternalLink, MessageCircle } from 'lucide-react';
import { CENTER_INFO, REPUTATION_POINTS } from '../data/centerData';

export function Reviews() {
  return (
    <section id="reviews" className="section section--cream">
      <div className="container">
        <div className="reputation-top">
          <div>
            <h2 className="section-title" style={{ marginBottom: 12 }}>
              Что пишут о центре на городских картах
            </h2>
            <p className="section-lead" style={{ maxWidth: 620 }}>
              Ниже собрана честная выжимка из открытых отзывов гостей в 2ГИС и городских
              справочниках: без выдуманных имён и шаблонных «восторженных» карточек.
            </p>
          </div>

          <a
            href={CENTER_INFO.mapLinks.twogis}
            target="_blank"
            rel="noopener noreferrer"
            className="rating-summary-box"
          >
            <span className="rating-big tabular">{CENTER_INFO.rating}</span>
            <div>
              <div className="rating-stars" aria-label="Рейтинг 4.6 из 5">
                {Array.from({ length: 5 }).map((_, idx) => (
                  <Star key={idx} size={15} fill="currentColor" />
                ))}
              </div>
              <div className="rating-caption">
                Оценка на 2ГИС <ExternalLink size={11} style={{ display: 'inline' }} />
              </div>
            </div>
          </a>
        </div>

        <div className="reputation-grid">
          {REPUTATION_POINTS.map((item) => (
            <article key={item.id} className="reputation-card">
              <div className="reputation-label">{item.label}</div>
              <h3 className="reputation-title">{item.title}</h3>
              <p className="reputation-detail">{item.detail}</p>
            </article>
          ))}
        </div>

        <div className="reputation-links">
          <a
            href={CENTER_INFO.mapLinks.twogis}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn--secondary btn--sm"
          >
            <span>Читать все отзывы на 2ГИС</span>
            <ExternalLink size={14} />
          </a>
          <a
            href={CENTER_INFO.vkUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn--secondary btn--sm"
          >
            <MessageCircle size={14} />
            <span>Обсуждения и новости во ВКонтакте</span>
          </a>
        </div>
      </div>
    </section>
  );
}
