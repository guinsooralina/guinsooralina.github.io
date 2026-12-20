import { createRoot } from 'react-dom/client';
import { Image, StyleSheet, Text, View, useWindowDimensions } from 'react-native-web';
import { disciplines } from './disciplines';

function Assignments() {
  return (
    <section id="assignments" style={{ paddingBlock: 44 }}>
      <h2 style={{ ...heading, fontSize: 32, marginBottom: 24 }}>Учебные дисциплины</h2>
      {disciplines.length === 0 && (
        <View style={styles.panel}>
          <Text style={styles.note}>Задания пока не опубликованы.</Text>
        </View>
      )}
      {disciplines.map(({ name, assignments }) => (
        <View key={name} style={styles.panel}>
          <h3 style={{ ...heading, fontSize: 24 }}>{name}</h3>
          {assignments.map(({ title, url }, index) => (
            <View key={url} style={styles.row}>
              <Text style={styles.note}>{index + 1}.</Text>
              <a style={link} href={url}>{title}</a>
            </View>
          ))}
        </View>
      ))}
    </section>
  );
}

function Portfolio() {
  const { width } = useWindowDimensions();
  const compact = width < 760;

  return (
    <View>
      <header style={{ backgroundColor: 'white' }}>
        <View style={[styles.container, styles.bar]}>
          <Text style={styles.brand}>Учебное портфолио</Text>
          <nav style={{ display: 'flex', gap: 24 }}>
            <a href="#assignments" style={link}>Дисциплины</a>
            <a href="https://github.com/guinsooralina" style={link}>GitHub ↗</a>
          </nav>
        </View>
      </header>
      <main>
        <div style={{ background: 'linear-gradient(115deg, #102641, #214b72)' }}>
          <View style={[styles.container, styles.profile, compact && styles.stacked]}>
            <Image
              source={{ uri: '/portrait.png' }}
              accessibilityLabel="Иванова Алина Даниловна"
              resizeMode="cover"
              style={compact ? styles.smallPhoto : styles.photo}
            />
            <h1 style={{
              ...heading,
              fontSize: compact ? 'clamp(28px, 9vw, 52px)' : 'min(6.2vw, 84px)',
              color: 'white',
            }}>
              Иванова<br />Алина Даниловна
            </h1>
          </View>
        </div>
        <View style={styles.container}>
          <Assignments />
        </View>
      </main>
    </View>
  );
}

const heading = {
  color: '#152e49',
  fontFamily: 'Georgia, serif',
  fontWeight: 400,
  lineHeight: 1.14,
  margin: 0,
};

const link = { minWidth: 0, overflowWrap: 'anywhere' as const, color: '#234f7b', font: '16px/1.5 Arial, sans-serif', textUnderlineOffset: 4 };

const styles = StyleSheet.create({
  container: { width: '88%', maxWidth: 1100, marginHorizontal: 'auto' },
  bar: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    flexWrap: 'wrap',
    gap: 14,
    paddingVertical: 22,
  },
  brand: { fontSize: 20, fontWeight: '600', color: '#152e49' },
  profile: {
    flexDirection: 'row-reverse',
    justifyContent: 'space-between',
    alignItems: 'center',
    paddingVertical: 40,
    gap: 24,
  },
  stacked: { flexDirection: 'column', alignItems: 'flex-start' },
  photo: { width: 222, height: 276, borderRadius: 8 },
  smallPhoto: { width: 150, height: 186, borderRadius: 6 },
  panel: {
    padding: 24,
    gap: 16,
    backgroundColor: 'white',
    borderColor: '#d8e1eb',
    borderWidth: 1,
    borderRadius: 8,
    marginBottom: 20,
  },
  row: { flexDirection: 'row', gap: 12, borderTopWidth: 1, borderColor: '#d8e1eb', paddingTop: 16 },
  note: { color: '#526477', fontSize: 16, lineHeight: 24 },
});

createRoot(document.getElementById('root')!).render(<Portfolio />);
