import { createRoot } from 'react-dom/client';
import { Image, View } from 'react-native-web';
import { disciplines } from './disciplines';
import './portfolio.css';

function Profile() {
  return (
    <aside aria-labelledby="name">
      <div className="portrait">
        <Image
          source={{ uri: '/portrait.png' }}
          accessibilityLabel="Иванова Алина Даниловна"
          resizeMode="cover"
          style={{ width: '100%', height: '100%', borderRadius: 6 }}
        />
      </div>
      <View style={{ alignItems: 'flex-start', gap: 8 }}>
        <h2 id="name">Иванова Алина Даниловна</h2>
        <a href="https://github.com/guinsooralina">github.com/guinsooralina</a>
      </View>
    </aside>
  );
}

function Assignments() {
  return (
    <section id="assignments" aria-labelledby="subjects">
      <h2 id="subjects">Учебные дисциплины</h2>
      {disciplines.length === 0 && <p>Пока нет опубликованных работ</p>}
      {disciplines.map(({ name, assignments }) => (
        <details key={name}>
          <summary>{name}</summary>
          {assignments.length === 0 ? (
            <p>Заданий пока нет</p>
          ) : (
            <ol>
              {assignments.map(({ title, url }) => (
                <li key={url}>
                  <a href={url}>{title}</a>
                </li>
              ))}
            </ol>
          )}
        </details>
      ))}
    </section>
  );
}

function Portfolio() {
  return (
    <>
      <header>
        <h1>Учебное портфолио</h1>
      </header>
      <main>
        <Profile />
        <Assignments />
      </main>
    </>
  );
}

createRoot(document.getElementById('root')!).render(<Portfolio />);
