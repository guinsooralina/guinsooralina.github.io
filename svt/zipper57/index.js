const { gzipSync } = require('node:zlib');

const CORS_HEADERS = { 'Access-Control-Allow-Origin': '*' };

/** Return the gzip archive of the file submitted in the multipart file field. */
exports.handler = async function handler(event) {
  const requestHeaders = Object.entries(event.headers ?? {});
  const contentType = requestHeaders.find(
    ([name]) => name.toLowerCase() === 'content-type'
  )?.[1];

  let file;
  if (/^multipart\/form-data\s*;/i.test(contentType ?? '') && typeof event.body === 'string') {
    const encoding = event.isBase64Encoded ? 'base64' : 'latin1';
    const body = Buffer.from(event.body, encoding);
    try {
      const request = new Response(body, { headers: { 'Content-Type': contentType } });
      file = (await request.formData()).get('file');
    } catch {
      file = null;
    }
  }

  if (!(file instanceof File)) {
    return {
      statusCode: 400,
      headers: { ...CORS_HEADERS, 'Content-Type': 'text/plain; charset=UTF-8' },
      body: 'Expected a multipart file field named file',
    };
  }

  const archive = gzipSync(Buffer.from(await file.arrayBuffer()));
  return {
    statusCode: 200,
    headers: {
      ...CORS_HEADERS,
      'Content-Type': 'application/gzip',
      'Content-Disposition': 'attachment; filename="result.gz"',
    },
    isBase64Encoded: true,
    body: archive.toString('base64'),
  };
};
