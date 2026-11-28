import { useState, useMemo } from 'react';
import { Search, Info } from 'lucide-react';
import { CATEGORY_TABS, SERVICES, type ServiceCategoryId } from '../data/centerData';

interface ServicesCatalogProps {
  activeCategory: 'all' | ServiceCategoryId;
  onCategoryChange: (category: 'all' | ServiceCategoryId) => void;
  onBookService: (serviceTitle: string) => void;
}

export function ServicesCatalog({
  activeCategory,
  onCategoryChange,
  onBookService,
}: ServicesCatalogProps) {
  const [query, setQuery] = useState('');

  const filteredServices = useMemo(() => {
    const normalized = query.trim().toLowerCase();
    return SERVICES.filter((item) => {
      const matchesCategory = activeCategory === 'all' || item.category === activeCategory;
      if (!matchesCategory) return false;
      if (!normalized) return true;
      return (
        item.title.toLowerCase().includes(normalized) ||
        item.description.toLowerCase().includes(normalized) ||
        item.categoryLabel.toLowerCase().includes(normalized)
      );
    });
  }, [activeCategory, query]);

  return (
    <section id="services" className="section">
      <div className="container">
        <div className="section-head-split">
          <h2 className="section-title">Услуги и ориентировочные цены</h2>
          <p className="section-lead">
            Можно записаться на один сеанс или объединить процедуры в курс со скидкой.
          </p>
        </div>

        <div className="catalog-controls">
          <div className="filter-tabs" role="tablist" aria-label="Фильтр услуг по категориям">
            {CATEGORY_TABS.map((tab) => (
              <button
                key={tab.id}
                type="button"
                role="tab"
                aria-selected={activeCategory === tab.id}
                className={`filter-tab ${activeCategory === tab.id ? 'is-active' : ''}`}
                onClick={() => onCategoryChange(tab.id)}
              >
                {tab.label}
              </button>
            ))}
          </div>

          <div className="catalog-search">
            <Search size={16} className="catalog-search-icon" />
            <input
              type="search"
              className="catalog-search-input"
              placeholder="Поиск процедуры (массаж, бочка, LPG...)"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              aria-label="Поиск по услугам"
            />
          </div>
        </div>

        {filteredServices.length > 0 ? (
          <div className="price-list">
            {filteredServices.map((service) => (
              <article key={service.id} className="price-row">
                <div className="price-row-main">
                  <div className="price-row-head">
                    <h3 className="price-row-title">{service.title}</h3>
                    <span className="price-row-cat">{service.categoryLabel}</span>
                    {service.popular && <span className="price-row-popular">Часто выбирают</span>}
                  </div>
                  <p className="price-row-desc">{service.description}</p>
                </div>

                <div className="price-row-value tabular">{service.priceNote}</div>

                <div>
                  <button
                    type="button"
                    className="btn btn--secondary btn--sm"
                    onClick={() => onBookService(service.title)}
                  >
                    Записаться
                  </button>
                </div>
              </article>
            ))}
          </div>
        ) : (
          <div className="catalog-empty">
            По запросу «{query}» ничего не найдено. Сбросьте фильтр или уточните услугу у
            администратора по телефону.
          </div>
        )}

        <div className="catalog-note">
          <Info size={17} style={{ flexShrink: 0, marginTop: 2, color: '#B06B74' }} />
          <span>
            Указаны ориентировочные цены по действующему прайсу центра. Точную стоимость с учётом
            зоны, длительности сеанса и скидки по абонементу подскажет администратор при записи.
          </span>
        </div>
      </div>
    </section>
  );
}
