const { constants, createPrivateKey, privateDecrypt } = require('node:crypto');

const HEADER_SEPARATOR = Buffer.from('\r\n\r\n');

function getHeader(headers, name) {
  const entry = Object.entries(headers || {}).find(
    ([headerName]) => headerName.toLowerCase() === name
  );
  return entry ? entry[1] : '';
}

function getFiles(body, boundary) {
  const marker = Buffer.from(`--${boundary}`);
  const nextMarker = Buffer.from(`\r\n--${boundary}`);
  const files = {};
  let position = body.indexOf(marker);

  if (position < 0) {
    throw new Error('Invalid multipart body');
  }

  position += marker.length;
  while (body.subarray(position, position + 2).toString() === '\r\n') {
    position += 2;
    const headersEnd = body.indexOf(HEADER_SEPARATOR, position);
    if (headersEnd < 0) {
      throw new Error('Invalid multipart headers');
    }

    const partHeaders = body.subarray(position, headersEnd).toString('latin1');
    const dataStart = headersEnd + HEADER_SEPARATOR.length;
    const dataEnd = body.indexOf(nextMarker, dataStart);
    if (dataEnd < 0) {
      throw new Error('Invalid multipart boundary');
    }

    const disposition = partHeaders.match(/^content-disposition:\s*([^\r\n]+)/im);
    const fieldName = disposition && disposition[1].match(/;\s*name=(?:"([^"]+)"|([^;\s]+))/i);
    if (fieldName) {
      files[fieldName[1] || fieldName[2]] = body.subarray(dataStart, dataEnd);
    }

    position = dataEnd + nextMarker.length;
  }

  if (!files.key || !files.secret) {
    throw new Error('Missing key or secret file');
  }

  return files;
}

function getCiphertext(secret, key) {
  const blockSize = key.asymmetricKeyDetails.modulusLength / 8;
  if (secret.length === blockSize) {
    return secret;
  }

  const text = secret.toString('utf8').trim();
  if (/^[0-9a-f]+$/i.test(text) && text.length === blockSize * 2) {
    return Buffer.from(text, 'hex');
  }

  if (/^[A-Za-z0-9+/]+={0,2}$/.test(text)) {
    const decoded = Buffer.from(text, 'base64');
    if (decoded.length === blockSize) {
      return decoded;
    }
  }

  return secret;
}

function decrypt(keyFile, secretFile) {
  const key = createPrivateKey(keyFile);
  const ciphertext = getCiphertext(secretFile, key);
  const padding = constants.RSA_PKCS1_OAEP_PADDING;

  try {
    return privateDecrypt({ key, padding, oaepHash: 'sha1' }, ciphertext);
  } catch {
    try {
      return privateDecrypt({ key, padding, oaepHash: 'sha256' }, ciphertext);
    } catch {
      return privateDecrypt(
        { key, padding: constants.RSA_PKCS1_PADDING },
        ciphertext
      );
    }
  }
}

/** Decrypt an RSA ciphertext uploaded with its private key. */
exports.handler = async function handler(event) {
  const headers = {
    'Content-Type': 'text/plain; charset=UTF-8',
    'Access-Control-Allow-Origin': '*',
  };

  try {
    const contentType = getHeader(event.headers, 'content-type');
    const boundaryMatch = contentType.match(/^multipart\/form-data\s*;.*?\bboundary=(?:"([^"]+)"|([^;\s]+))/i);
    if (!boundaryMatch || typeof event.body !== 'string') {
      throw new Error('Expected multipart/form-data');
    }

    const body = Buffer.from(event.body, event.isBase64Encoded ? 'base64' : 'latin1');
    const files = getFiles(body, boundaryMatch[1] || boundaryMatch[2]);
    const plaintext = decrypt(files.key, files.secret);
    return { statusCode: 200, headers, body: plaintext.toString('utf8') };
  } catch {
    return { statusCode: 400, headers, body: 'Unable to decrypt' };
  }
};
