import { createRoot } from 'react-dom/client';
import { Image, View } from 'react-native-web';
import { disciplines } from './disciplines';
import './portfolio.css';

function Assignments() {
  return (
    <section id="assignments">
      <h2>Учебные дисциплины</h2>
      {disciplines.length === 0 && <p>Пока нет опубликованных работ</p>}
      {disciplines.map(({ name, assignments }) => (
        <article key={name}>
          <h3>{name}</h3>
          <ol>
            {assignments.map(({ title, url }) => (
              <li key={url}>
                <a href={url}>{title}</a>
              </li>
            ))}
          </ol>
        </article>
      ))}
    </section>
  );
}

function Portfolio() {
  return (
    <>
      <header>
        <div className="brand">
          <img src="/monogram.svg" width="56" height="42" alt="" />
          Учебное портфолио
        </div>
        <a href="#assignments">
          Дисциплины
          <svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true">
            <path d="M10 3v14m-6-6 6 6 6-6" />
          </svg>
        </a>
      </header>
      <main>
        <section className="profile" aria-labelledby="name">
          <View style={{ alignItems: 'flex-start', gap: 32 }}>
            <h1 id="name">Иванова<br /><span>Алина</span><br />Даниловна</h1>
            <a href="https://github.com/guinsooralina" aria-label="GitHub Алины Ивановой">
              github.com/guinsooralina
              <svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true">
                <path d="M4 16 16 4M5 4h11v11" />
              </svg>
            </a>
          </View>
          <div className="portrait">
            <Image
              source={{ uri: '/portrait.png' }}
              accessibilityLabel="Иванова Алина Даниловна"
              resizeMode="cover"
              style={{ width: '100%', height: '100%' }}
            />
          </div>
        </section>
        <Assignments />
      </main>
    </>
  );
}

createRoot(document.getElementById('root')!).render(<Portfolio />);
