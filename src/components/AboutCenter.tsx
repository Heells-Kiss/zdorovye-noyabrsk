import { CENTER_FACTS } from '../data/centerData';

export function AboutCenter() {
  return (
    <section id="about" className="section">
      <div className="container about-grid">
        <div className="about-media">
          <figure className="about-img-card">
            <img
              src="./images/hydro-cedar.jpg"
              alt="Кедровая фитобочка и полотенца в SPA-кабинете центра"
            />
            <figcaption className="about-img-caption">
              Две кедровые фитобочки (взрослым и детям)
            </figcaption>
          </figure>

          <figure className="about-img-card">
            <img
              src="./images/body-care.jpg"
              alt="Тёплые камни и масло для ручного массажа"
            />
            <figcaption className="about-img-caption">Ручной массаж и SPA</figcaption>
          </figure>
        </div>

        <div>
          <h2 className="section-title" style={{ marginBottom: 14 }}>
            Как устроен приём в центре
          </h2>
          <p className="section-lead">
            Работаем в Ноябрьске с 2010-х годов: принимаем по предварительной записи, чтобы в
            кабинетах не было очереди и суеты.
          </p>

          <div className="facts-list">
            {CENTER_FACTS.map((fact) => (
              <div key={fact.title} className="fact-row">
                <h3 className="fact-title">{fact.title}</h3>
                <p className="fact-text">{fact.text}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
