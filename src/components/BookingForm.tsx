import { useState, useEffect, type FormEvent } from 'react';
import { CheckCircle2, Copy, Check, MessageCircle } from 'lucide-react';
import { CENTER_INFO, PROGRAMS, SERVICES } from '../data/centerData';

interface BookingFormProps {
  preselectedService?: string;
  idPrefix: string;
}

const SERVICE_OPTIONS = [
  'Консультация и подбор программы',
  ...PROGRAMS.map((p) => `Программа «${p.title}»`),
  ...SERVICES.map((s) => s.title),
];

export function BookingForm({ preselectedService, idPrefix }: BookingFormProps) {
  const [name, setName] = useState('');
  const [phone, setPhone] = useState('');
  const [service, setService] = useState(
    preselectedService && preselectedService.trim()
      ? preselectedService
      : 'Консультация и подбор программы'
  );
  const [comment, setComment] = useState('');
  const [agreed, setAgreed] = useState(true);
  const [error, setError] = useState('');
  const [submitted, setSubmitted] = useState(false);
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    if (preselectedService && preselectedService.trim()) {
      setService(preselectedService);
      setSubmitted(false);
    }
  }, [preselectedService]);

  const buildApplicationText = () => {
    const lines = [
      'Здравствуйте! Хочу записаться в Центр Здоровья и Коррекции фигуры.',
      `Имя: ${name.trim()}`,
      `Телефон: ${phone.trim()}`,
      `Процедура: ${service}`,
    ];
    if (comment.trim()) {
      lines.push(`Пожелания: ${comment.trim()}`);
    }
    return lines.join('\n');
  };

  const copyApplicationText = async (text: string) => {
    try {
      if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(text);
        setCopied(true);
        return true;
      }
    } catch {
      // Игнорируем ошибку доступа к буферу и оставляем ручное копирование
    }
    setCopied(false);
    return false;
  };

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const digits = phone.replace(/\D/g, '');
    if (!name.trim()) {
      setError('Пожалуйста, укажите ваше имя.');
      return;
    }
    if (digits.length < 10) {
      setError('Укажите корректный номер телефона для связи.');
      return;
    }
    if (!agreed) {
      setError('Необходимо согласие на обработку контактных данных.');
      return;
    }
    setError('');

    const messageText = buildApplicationText();
    await copyApplicationText(messageText);
    setSubmitted(true);

    // Открываем диалог сообщества ВК в новой вкладке
    window.open(CENTER_INFO.vkMessageUrl, '_blank', 'noopener,noreferrer');
  };

  if (submitted) {
    const messageText = buildApplicationText();
    return (
      <div className="booking-success" role="status">
        <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
          <CheckCircle2 size={24} color="#96555E" />
          <span className="booking-success-title">Текст заявки готов для ВК</span>
        </div>

        <p style={{ fontSize: 14, color: '#2F211E' }}>
          {copied
            ? 'Текст заявки уже скопирован в буфер обмена. Если открылся диалог ВКонтакте, просто вставьте его и отправьте.'
            : 'Скопируйте текст ниже и отправьте его в диалог группы ВКонтакте.'}
        </p>

        <div className="booking-copy-box">{messageText}</div>

        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10 }}>
          <a
            href={CENTER_INFO.vkMessageUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn--primary btn--sm"
          >
            <MessageCircle size={15} />
            <span>Открыть диалог ВК</span>
          </a>

          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => copyApplicationText(messageText)}
          >
            {copied ? <Check size={15} /> : <Copy size={15} />}
            <span>{copied ? 'Скопировано' : 'Скопировать текст'}</span>
          </button>

          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => setSubmitted(false)}
          >
            Изменить
          </button>
        </div>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} noValidate>
      <div className="form-grid">
        <div className="form-field">
          <label className="form-label" htmlFor={`${idPrefix}-name`}>
            Ваше имя
          </label>
          <input
            id={`${idPrefix}-name`}
            type="text"
            className="form-input"
            placeholder="Например, Анна"
            value={name}
            onChange={(e) => setName(e.target.value)}
            required
          />
        </div>

        <div className="form-field">
          <label className="form-label" htmlFor={`${idPrefix}-phone`}>
            Телефон
          </label>
          <input
            id={`${idPrefix}-phone`}
            type="tel"
            className="form-input tabular"
            placeholder="+7 (912) 000-00-00"
            value={phone}
            onChange={(e) => setPhone(e.target.value)}
            required
          />
        </div>

        <div className="form-field form-field--full">
          <label className="form-label" htmlFor={`${idPrefix}-service`}>
            Интересующая услуга или программа
          </label>
          <select
            id={`${idPrefix}-service`}
            className="form-select"
            value={service}
            onChange={(e) => setService(e.target.value)}
          >
            {!SERVICE_OPTIONS.includes(service) && <option value={service}>{service}</option>}
            {SERVICE_OPTIONS.map((option) => (
              <option key={option} value={option}>
                {option}
              </option>
            ))}
          </select>
        </div>

        <div className="form-field form-field--full">
          <label className="form-label" htmlFor={`${idPrefix}-comment`}>
            Удобный день или пожелания (необязательно)
          </label>
          <textarea
            id={`${idPrefix}-comment`}
            className="form-textarea"
            placeholder="Например: вечернее время после 18:00 или вопросы по абонементу"
            value={comment}
            onChange={(e) => setComment(e.target.value)}
          />
        </div>

        <div className="form-field form-field--full">
          <label className="form-consent">
            <input
              type="checkbox"
              checked={agreed}
              onChange={(e) => setAgreed(e.target.checked)}
            />
            <span>Соглашаюсь на передачу указанных контактов для связи по записи</span>
          </label>
        </div>

        {error && (
          <div className="form-field form-field--full">
            <div className="form-error" role="alert">
              {error}
            </div>
          </div>
        )}

        <div className="form-field form-field--full">
          <button type="submit" className="btn btn--primary" style={{ width: '100%' }}>
            <MessageCircle size={16} />
            <span>Перейти в диалог ВК с заявкой</span>
          </button>
        </div>
      </div>
    </form>
  );
}
