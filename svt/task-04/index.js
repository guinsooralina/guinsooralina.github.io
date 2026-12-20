/** Return the request header and body as JSON for the fourth assignment. */
exports.handler = async function handler(event) {
  const headers = event.headers || {};
  const testHeader = Object.entries(headers).find(
    ([name]) => name.toLowerCase() === 'x-test'
  );
  const requestBody = event.body || '';
  const body = event.isBase64Encoded
    ? Buffer.from(requestBody, 'base64').toString('utf8')
    : requestBody;

  return {
    statusCode: 200,
    headers: {
      'Content-Type': 'application/json',
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET,POST,PUT,DELETE,OPTIONS',
      'Access-Control-Allow-Headers':
        'x-test,ngrok-skip-browser-warning,Content-Type,Accept,Access-Control-Allow-Headers',
    },
    body: JSON.stringify({
      message: '1155283',
      'x-result': testHeader ? testHeader[1] : '',
      'x-body': body,
    }),
  };
};
