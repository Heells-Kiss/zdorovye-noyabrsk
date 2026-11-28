import { CENTER_INFO } from '../data/centerData';

export function Footer() {
  return (
    <footer className="site-footer">
      <div className="container">
        <div className="footer-top">
          <div>
            <div className="footer-brand">{CENTER_INFO.name}</div>
            <div style={{ marginTop: 4 }}>
              {CENTER_INFO.fullAddress} · {CENTER_INFO.addressDetails}
            </div>
          </div>

          <div className="footer-links">
            <a href="#directions">Направления</a>
            <a href="#services">Услуги и цены</a>
            <a href="#programs">Программы</a>
            <a href="#faq">Вопросы</a>
            <a href={CENTER_INFO.vkUrl} target="_blank" rel="noopener noreferrer">
              ВКонтакте
            </a>
          </div>
        </div>

        <div className="footer-bottom">
          <span>
            © {new Date().getFullYear()} {CENTER_INFO.name}, г. Ноябрьск.
          </span>
          <span>
            Информация и цены («от») носят справочный характер и не являются публичной офертой.
          </span>
        </div>
      </div>
    </footer>
  );
}
