import { PROGRAMS } from '../data/centerData';

interface ProgramsProps {
  onSelectProgram: (programTitle: string) => void;
}

export function Programs({ onSelectProgram }: ProgramsProps) {
  return (
    <section id="programs" className="section section--pine">
      <div className="container">
        <div className="section-head-split">
          <h2 className="section-title">Комплексные программы и абонементы</h2>
          <p className="section-lead">
            Готовые связки процедур для тех, кто хочет пройти курс системно и сэкономить на
            абонементе.
          </p>
        </div>

        <div className="programs-grid">
          {PROGRAMS.map((program) => (
            <article key={program.id} className="program-card">
              <div>
                <h3 className="program-title">{program.title}</h3>
                <div className="program-goal">{program.goal}</div>

                <ol className="program-steps">
                  {program.steps.map((step, index) => (
                    <li key={step} className="program-step">
                      <span className="program-step-num tabular">{index + 1}.</span>
                      <span>{step}</span>
                    </li>
                  ))}
                </ol>

                <p className="program-desc">{program.description}</p>
              </div>

              <div className="program-footer">
                <span className="program-note">{program.note}</span>
                <button
                  type="button"
                  className="btn btn--light"
                  onClick={() => onSelectProgram(`Программа «${program.title}»`)}
                >
                  Уточнить стоимость курса
                </button>
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
