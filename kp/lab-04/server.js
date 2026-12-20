import express from 'express';
import multer from 'multer';
import { PNG } from 'pngjs';

const app = express();
const upload = multer({ limits: { fileSize: 5 * 1024 ** 2, files: 1 } });

app.get('/login', (_, res) => res.json({ author: '1155283' }));
app.post('/size2json', (req, res) => {
  upload.single('image')(req, res, (error) => {
    const data = req.file?.buffer;
    const invalid = () => res.json({ result: 'invalid filetype' });
    if (error || !data || data.length < 33 || data.toString('ascii', 12, 16) !== 'IHDR') {
      return invalid();
    }
    const width = data.readUInt32BE(16);
    const height = data.readUInt32BE(20);
    if (!width || !height || width * height > 12_000_000) return invalid();
    try {
      const png = PNG.sync.read(data);
      res.json({ width: png.width, height: png.height });
    } catch {
      invalid();
    }
  });
});
app.use(express.static('dist'));
app.listen(8814, '127.0.0.1');
