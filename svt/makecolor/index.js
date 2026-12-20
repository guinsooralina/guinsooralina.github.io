const { deflateSync } = require('node:zlib');

const PNG_SIGNATURE = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
const MAX_RAW_BYTES = 64 * 1024 * 1024;

function crc32(buffer) {
  let crc = 0xffffffff;

  for (const byte of buffer) {
    crc ^= byte;
    for (let bit = 0; bit < 8; bit += 1) {
      crc = (crc >>> 1) ^ (0xedb88320 & -(crc & 1));
    }
  }

  return (crc ^ 0xffffffff) >>> 0;
}

function makeChunk(type, data) {
  const name = Buffer.from(type, 'ascii');
  const length = Buffer.alloc(4);
  length.writeUInt32BE(data.length);
  const checksum = Buffer.alloc(4);
  checksum.writeUInt32BE(crc32(Buffer.concat([name, data])));
  return Buffer.concat([length, name, data, checksum]);
}

function makePng(width, height, red, green, blue) {
  const rowLength = width * 3 + 1;
  const rawPixels = Buffer.alloc(rowLength * height);

  for (let y = 0; y < height; y += 1) {
    for (let x = 0; x < width; x += 1) {
      const pixel = y * rowLength + 1 + x * 3;
      rawPixels[pixel] = red;
      rawPixels[pixel + 1] = green;
      rawPixels[pixel + 2] = blue;
    }
  }

  const header = Buffer.alloc(13);
  header.writeUInt32BE(width, 0);
  header.writeUInt32BE(height, 4);
  header[8] = 8;
  header[9] = 2;

  return Buffer.concat([
    PNG_SIGNATURE,
    makeChunk('IHDR', header),
    makeChunk('IDAT', deflateSync(rawPixels)),
    makeChunk('IEND', Buffer.alloc(0)),
  ]);
}

function parseInteger(value, minimum, maximum) {
  const text = typeof value === 'number' ? String(value) : value;
  if (typeof text !== 'string' || !/^\d+$/.test(text)) {
    return null;
  }

  const number = Number(text);
  return Number.isSafeInteger(number) && number >= minimum && number <= maximum
    ? number
    : null;
}

/** Generate a solid-color PNG from the query string. */
exports.handler = async function handler(event) {
  const query = event.queryStringParameters || {};
  const width = parseInteger(query.width, 1, 0x7fffffff);
  const height = parseInteger(query.height, 1, 0x7fffffff);
  const red = parseInteger(query.r, 0, 255);
  const green = parseInteger(query.g, 0, 255);
  const blue = parseInteger(query.b, 0, 255);

  if (
    width === null ||
    height === null ||
    red === null ||
    green === null ||
    blue === null ||
    (width * 3 + 1) * height > MAX_RAW_BYTES
  ) {
    return {
      statusCode: 400,
      headers: { 'Content-Type': 'text/plain; charset=UTF-8' },
      body: 'Invalid image parameters',
    };
  }

  return {
    statusCode: 200,
    headers: {
      'Content-Type': 'image/png',
      'Access-Control-Allow-Origin': '*',
    },
    isBase64Encoded: true,
    body: makePng(width, height, red, green, blue).toString('base64'),
  };
};
