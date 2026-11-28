import { useState } from 'react';
import { ChevronDown, Phone } from 'lucide-react';
import { CENTER_INFO, FAQS } from '../data/centerData';

export function Faq() {
  const [openId, setOpenId] = useState<string | null>(FAQS[0].id);

  return (
    <section id="faq" className="section">
      <div className="container faq-layout">
        <div>
          <h2 className="section-title" style={{ marginBottom: 14 }}>
            Частые вопросы
          </h2>
          <p className="section-lead">
            То, что обычно спрашивают перед первым визитом: цены, абонементы, детский массаж и
            вход на Советской, 93.
          </p>

          <div className="faq-support-card">
            <div className="faq-support-title">Проще уточнить голосом?</div>
            <p className="faq-support-text">
              Администратор подскажет свободное время на нужную неделю и расскажет о противопоказаниях.
            </p>
            <a href={CENTER_INFO.phones[0].href} className="btn btn--secondary btn--sm">
              <Phone size={15} />
              <span className="tabular">{CENTER_INFO.phones[0].display}</span>
            </a>
          </div>
        </div>

        <div className="faq-list">
          {FAQS.map((item) => {
            const isOpen = openId === item.id;
            return (
              <div key={item.id} className={`faq-item ${isOpen ? 'is-open' : ''}`}>
                <button
                  type="button"
                  className="faq-trigger"
                  aria-expanded={isOpen}
                  onClick={() => setOpenId(isOpen ? null : item.id)}
                >
                  <span>{item.question}</span>
                  <ChevronDown size={18} className="faq-chevron" />
                </button>
                {isOpen && <div className="faq-answer">{item.answer}</div>}
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
