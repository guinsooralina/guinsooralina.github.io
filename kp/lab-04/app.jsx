import React, { useState } from 'react';
import { createRoot } from 'react-dom/client';

function Inspector() {
  const [last, setLast] = useState(() => JSON.parse(localStorage.getItem('lastPNG')));
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState('');

  async function submit(event) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    const file = form.get('image');
    if (file.size > 5 * 1024 ** 2) return setMessage('Файл больше 5 МиБ.');
    setBusy(true);
    try {
      const response = await fetch('/size2json', { method: 'POST', body: form });
      const { width, height } = await response.json();
      if (!response.ok || !width || !height) return setMessage('Не удалось прочитать PNG.');
      const bitmap = await createImageBitmap(file);
      const canvas = document.createElement('canvas');
      const scale = Math.min(1, 320 / Math.max(width, height));
      canvas.width = Math.max(1, Math.round(width * scale));
      canvas.height = Math.max(1, Math.round(height * scale));
      canvas.getContext('2d').drawImage(bitmap, 0, 0, canvas.width, canvas.height);
      bitmap.close();
      const result = { name: file.name, width, height, preview: canvas.toDataURL() };
      setLast(result);
      localStorage.setItem('lastPNG', JSON.stringify(result));
      setMessage('Размеры получены.');
    } catch {
      setMessage('Ошибка при загрузке или сохранении результата.');
    } finally {
      setBusy(false);
    }
  }

  return <>
    <h1>Размеры PNG</h1>
    <form onSubmit={submit}>
      <label htmlFor="image">PNG до 5 МиБ и 12 млн пикселей</label>
      <input id="image" type="file" name="image" accept="image/png" required />
      <button disabled={busy}>{busy ? 'Проверяю…' : 'Узнать размеры'}</button>
    </form>
    <p role="status">{message}</p>
    {last && <figure>
      <img src={last.preview} alt="Миниатюра последнего файла" />
      <figcaption>{last.name} · {last.width} × {last.height} пикселей</figcaption>
      <button onClick={() => { localStorage.removeItem('lastPNG'); setLast(null); }}>Забыть файл</button>
    </figure>}
  </>;
}

createRoot(document.getElementById('root')).render(<Inspector />);
