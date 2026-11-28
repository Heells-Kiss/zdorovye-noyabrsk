import { MapPin, Phone, Clock, ExternalLink, MessageCircle } from 'lucide-react';
import { CENTER_INFO } from '../data/centerData';
import { BookingForm } from './BookingForm';
import { LocationScheme } from './LocationScheme';

interface BookingAndContactsProps {
  selectedService?: string;
}

export function BookingAndContacts({ selectedService }: BookingAndContactsProps) {
  return (
    <section id="contacts" className="section section--cream">
      <div className="container">
        <div className="section-head-split">
          <h2 className="section-title">Запись и контакты в Ноябрьске</h2>
          <p className="section-lead">
            Заполните заявку для быстрого перехода в диалог ВКонтакте или позвоните администратору.
          </p>
        </div>

        <div className="contact-grid">
          <div className="booking-card">
            <h3 className="display-title" style={{ fontSize: 30, marginBottom: 6 }}>
              Записаться через ВКонтакте
            </h3>
            <p style={{ fontSize: 14.5, color: '#685550' }}>
              При отправке мы сразу скопируем готовый текст заявки с выбранной процедурой и откроем
              диалог с администратором в ВК.
            </p>
            <BookingForm preselectedService={selectedService} idPrefix="inline" />
          </div>

          <aside className="contacts-panel">
            <div className="contact-items">
              <div className="contact-row">
                <MapPin size={20} className="contact-icon" />
                <div>
                  <div className="contact-label">Адрес</div>
                  <div className="contact-value">{CENTER_INFO.fullAddress}</div>
                  <div className="contact-sub">{CENTER_INFO.addressDetails}</div>
                </div>
              </div>

              <div className="contact-row">
                <Phone size={20} className="contact-icon" />
                <div>
                  <div className="contact-label">Телефоны администратора</div>
                  {CENTER_INFO.phones.map((phone) => (
                    <a key={phone.href} href={phone.href} className="contact-value tabular">
                      {phone.display}
                    </a>
                  ))}
                </div>
              </div>

              <div className="contact-row">
                <Clock size={20} className="contact-icon" />
                <div>
                  <div className="contact-label">Приём</div>
                  <div className="contact-value" style={{ fontSize: 15.5 }}>
                    По предварительной записи
                  </div>
                  <div className="contact-sub">
                    Точный график работы и свободные окна уточняйте по телефону или в ВК
                  </div>
                </div>
              </div>
            </div>

            <LocationScheme />

            <div className="contact-buttons">
              <a
                href={CENTER_INFO.vkMessageUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="btn btn--light btn--sm"
              >
                <MessageCircle size={15} />
                <span>Написать в ВК</span>
              </a>
              <a
                href={CENTER_INFO.mapLinks.twogis}
                target="_blank"
                rel="noopener noreferrer"
                className="btn btn--outline-light btn--sm"
              >
                <span>Маршрут в 2ГИС</span>
                <ExternalLink size={14} />
              </a>
              <a
                href={CENTER_INFO.mapLinks.yandex}
                target="_blank"
                rel="noopener noreferrer"
                className="btn btn--outline-light btn--sm"
              >
                <span>Яндекс Карты</span>
                <ExternalLink size={14} />
              </a>
            </div>
          </aside>
        </div>
      </div>
    </section>
  );
}
