import { useState } from 'react';
import { type ServiceCategoryId } from './data/centerData';
import { Header } from './components/Header';
import { Hero } from './components/Hero';
import { Directions } from './components/Directions';
import { ServicesCatalog } from './components/ServicesCatalog';
import { Programs } from './components/Programs';
import { AboutCenter } from './components/AboutCenter';
import { Reviews } from './components/Reviews';
import { Faq } from './components/Faq';
import { BookingAndContacts } from './components/BookingAndContacts';
import { Footer } from './components/Footer';
import { BookingModal } from './components/BookingModal';

export function App() {
  const [activeCategory, setActiveCategory] = useState<'all' | ServiceCategoryId>('all');
  const [selectedService, setSelectedService] = useState<string | undefined>(undefined);
  const [modalOpen, setModalOpen] = useState(false);

  const handleSelectDirection = (category: ServiceCategoryId) => {
    setActiveCategory(category);
    const el = document.getElementById('services');
    if (el) {
      el.scrollIntoView({ behavior: 'smooth' });
    }
  };

  const handleOpenBooking = (serviceTitle?: string) => {
    if (serviceTitle) {
      setSelectedService(serviceTitle);
    }
    setModalOpen(true);
  };

  const handleSelectProgram = (programTitle: string) => {
    setSelectedService(programTitle);
    setModalOpen(true);
  };

  return (
    <>
      <Header onOpenBooking={handleOpenBooking} />
      <main>
        <Hero onOpenBooking={handleOpenBooking} />
        <Directions onSelectDirection={handleSelectDirection} />
        <ServicesCatalog
          activeCategory={activeCategory}
          onCategoryChange={setActiveCategory}
          onBookService={handleOpenBooking}
        />
        <Programs onSelectProgram={handleSelectProgram} />
        <AboutCenter />
        <Reviews />
        <Faq />
        <BookingAndContacts selectedService={selectedService} />
      </main>
      <Footer />
      <BookingModal
        isOpen={modalOpen}
        preselectedService={selectedService}
        onClose={() => setModalOpen(false)}
      />
    </>
  );
}

export default App;
