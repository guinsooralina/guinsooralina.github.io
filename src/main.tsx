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
          style={{ width: '100%', height: '100%' }}
        />
      </div>
      <View style={{ alignItems: 'flex-start', gap: 16 }}>
        <h2 id="name">Иванова<br />Алина Даниловна</h2>
        <a href="https://github.com/guinsooralina" aria-label="GitHub Алины Ивановой">
          github.com/guinsooralina
          <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true">
            <path d="M3 13 13 3M4 3h9v9" />
          </svg>
        </a>
      </View>
    </aside>
  );
}

function Assignments() {
  return (
    <section id="assignments" aria-labelledby="subjects">
      <h2 id="subjects">Учебные дисциплины</h2>
      {disciplines.length === 0 && (
        <div className="empty">
          <img src="/notebook.svg" width="160" height="102" alt="" />
          <p>Пока нет опубликованных работ</p>
        </div>
      )}
      {disciplines.map(({ name, folderUrl, assignments }) => (
        <details key={name} open={disciplines.length === 1}>
          <summary>{name}</summary>
          {assignments.length === 0 ? (
            <div className="empty">
              <img src="/notebook.svg" width="160" height="102" alt="" />
              <p>Заданий пока нет</p>
            </div>
          ) : (
            <ol>
              {assignments.map(({ title, url }) => (
                <li key={url}>
                  <a href={url}>{title}</a>
                </li>
              ))}
            </ol>
          )}
          <a className="folder" href={folderUrl}>Папка курса на GitHub</a>
        </details>
      ))}
    </section>
  );
}

function Portfolio() {
  const hasWork = disciplines.some(({ assignments }) => assignments.length > 0);

  return (
    <div className={hasWork ? 'archive' : 'intro'}>
      <header>
        <h1>Учебное портфолио</h1>
      </header>
      <main>
        <Profile />
        <Assignments />
      </main>
    </div>
  );
}

createRoot(document.getElementById('root')!).render(<Portfolio />);
