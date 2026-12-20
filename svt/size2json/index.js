const PNG_SIGNATURE = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
const HEADER_SEPARATOR = Buffer.from('\r\n\r\n');

function getHeader(headers, name) {
  const entry = Object.entries(headers || {}).find(
    ([headerName]) => headerName.toLowerCase() === name
  );
  return entry ? entry[1] : '';
}

function getImage(body, boundary) {
  const marker = Buffer.from(`--${boundary}`);
  const nextMarker = Buffer.from(`\r\n--${boundary}`);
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
    if (fieldName && (fieldName[1] || fieldName[2]) === 'image') {
      return body.subarray(dataStart, dataEnd);
    }

    position = dataEnd + nextMarker.length;
  }

  throw new Error('Missing image field');
}

function getPngSize(image) {
  if (
    image.length < 24 ||
    !image.subarray(0, 8).equals(PNG_SIGNATURE) ||
    image.readUInt32BE(8) !== 13 ||
    image.toString('ascii', 12, 16) !== 'IHDR'
  ) {
    throw new Error('Invalid PNG image');
  }

  const width = image.readUInt32BE(16);
  const height = image.readUInt32BE(20);
  if (width === 0 || height === 0) {
    throw new Error('Invalid PNG dimensions');
  }

  return { width, height };
}

/** Return the pixel dimensions of a PNG uploaded as the multipart image field. */
exports.handler = async function handler(event) {
  const contentType = getHeader(event.headers, 'content-type');
  const boundaryMatch = contentType.match(/^multipart\/form-data\s*;.*?\bboundary=(?:"([^"]+)"|([^;\s]+))/i);

  try {
    if (!boundaryMatch || typeof event.body !== 'string') {
      throw new Error('Expected multipart/form-data with an image field');
    }

    const body = Buffer.from(event.body, event.isBase64Encoded ? 'base64' : 'latin1');
    const image = getImage(body, boundaryMatch[1] || boundaryMatch[2]);
    return {
      statusCode: 200,
      headers: {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*',
      },
      body: JSON.stringify(getPngSize(image)),
    };
  } catch (error) {
    return {
      statusCode: 400,
      headers: {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*',
      },
      body: JSON.stringify({ error: error.message }),
    };
  }
};
