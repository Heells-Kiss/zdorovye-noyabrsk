import { useEffect } from 'react';
import { X } from 'lucide-react';
import { BookingForm } from './BookingForm';

interface BookingModalProps {
  isOpen: boolean;
  preselectedService?: string;
  onClose: () => void;
}

export function BookingModal({ isOpen, preselectedService, onClose }: BookingModalProps) {
  useEffect(() => {
    if (!isOpen) return;
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Escape') {
        onClose();
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  return (
    <div
      className="modal-backdrop"
      role="dialog"
      aria-modal="true"
      aria-labelledby="booking-modal-title"
      onClick={(e) => {
        if (e.target === e.currentTarget) {
          onClose();
        }
      }}
    >
      <div className="modal-dialog">
        <button
          type="button"
          className="modal-close"
          onClick={onClose}
          aria-label="Закрыть окно записи"
        >
          <X size={18} />
        </button>

        <h3 id="booking-modal-title" className="display-title" style={{ fontSize: 32, marginBottom: 8 }}>
          Запись через ВКонтакте
        </h3>
        <p style={{ fontSize: 14.5, color: '#685550' }}>
          Мы подготовим и скопируем текст заявки, затем сразу откроем диалог с администратором.
        </p>

        <BookingForm preselectedService={preselectedService} idPrefix="modal" />
      </div>
    </div>
  );
}
