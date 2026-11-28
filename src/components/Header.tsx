import { useState, useEffect } from 'react';
import { Phone, Menu, X, ArrowRight } from 'lucide-react';
import { CENTER_INFO } from '../data/centerData';

interface HeaderProps {
  onOpenBooking: (preselectedService?: string) => void;
}

const NAV_ITEMS = [
  { href: '#directions', label: 'Направления' },
  { href: '#services', label: 'Прайс' },
  { href: '#programs', label: 'Программы' },
  { href: '#about', label: 'О центре' },
  { href: '#reviews', label: 'Отзывы' },
  { href: '#contacts', label: 'Контакты' },
];

export function Header({ onOpenBooking }: HeaderProps) {
  const [menuOpen, setMenuOpen] = useState(false);

  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Escape') {
        setMenuOpen(false);
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, []);

  const handleNavClick = () => {
    setMenuOpen(false);
  };

  return (
    <>
      <header className="site-header">
        <div className="container header-inner">
          <a href="#top" className="brand-lockup" aria-label={CENTER_INFO.name}>
            <span className="brand-monogram" aria-hidden="true">
              ЦЗ
            </span>
            <span className="brand-text">
              <span className="brand-name">{CENTER_INFO.shortName}</span>
              <span className="brand-sub">Ноябрьск · Советская, 93</span>
            </span>
          </a>

          <nav className="desktop-nav" aria-label="Основная навигация">
            {NAV_ITEMS.map((item) => (
              <a key={item.href} href={item.href} className="nav-link">
                {item.label}
              </a>
            ))}
          </nav>

          <div className="header-actions">
            <a href={CENTER_INFO.phones[0].href} className="header-phone tabular">
              <Phone size={15} />
              <span>{CENTER_INFO.phones[0].display}</span>
            </a>

            <button
              type="button"
              className="btn btn--primary btn--sm"
              onClick={() => onOpenBooking()}
            >
              Записаться
            </button>

            <button
              type="button"
              className="burger-btn"
              aria-label={menuOpen ? 'Закрыть меню' : 'Открыть меню'}
              aria-expanded={menuOpen}
              onClick={() => setMenuOpen((prev) => !prev)}
            >
              {menuOpen ? <X size={20} /> : <Menu size={20} />}
            </button>
          </div>
        </div>
      </header>

      <div className={`mobile-drawer ${menuOpen ? 'is-open' : ''}`} aria-hidden={!menuOpen}>
        <nav aria-label="Мобильное меню">
          <ul className="mobile-nav-list">
            {NAV_ITEMS.map((item) => (
              <li key={item.href}>
                <a href={item.href} className="mobile-nav-link" onClick={handleNavClick}>
                  <span>{item.label}</span>
                  <ArrowRight size={16} />
                </a>
              </li>
            ))}
          </ul>
        </nav>

        <div className="mobile-drawer-footer">
          <a href={CENTER_INFO.phones[0].href} className="btn btn--secondary">
            <Phone size={16} />
            <span className="tabular">{CENTER_INFO.phones[0].display}</span>
          </a>
          <button
            type="button"
            className="btn btn--primary"
            onClick={() => {
              setMenuOpen(false);
              onOpenBooking();
            }}
          >
            Записаться на приём
          </button>
        </div>
      </div>
    </>
  );
}
