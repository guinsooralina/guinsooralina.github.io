const { MongoClient } = require('mongodb');

const RESPONSE_HEADERS = {
  'Access-Control-Allow-Origin': '*',
  'Content-Type': 'text/plain; charset=UTF-8',
};

function respond(statusCode, body) {
  return { statusCode, headers: RESPONSE_HEADERS, body };
}

/** Insert one user supplied as URL-encoded form data. */
exports.handler = async function handler(event) {
  const body = event.isBase64Encoded
    ? Buffer.from(event.body ?? '', 'base64').toString('utf8')
    : event.body ?? '';
  const form = new URLSearchParams(body);

  if (!form.has('login') || !form.has('password') || !form.has('URL')) {
    return respond(400, 'Missing login, password, or URL');
  }

  const connectionString = form.get('URL');
  if (!/^mongodb(?:\+srv)?:\/\//.test(connectionString)) {
    return respond(400, 'Invalid MongoDB URL');
  }

  let client;
  try {
    client = new MongoClient(connectionString, {
      useNewUrlParser: true,
      useUnifiedTopology: true,
      serverSelectionTimeoutMS: 10000,
    });
    await client.connect();
    await client.db().collection('users').insertOne({
      login: form.get('login'),
      password: form.get('password'),
    });
    return respond(200, 'OK');
  } catch {
    return respond(502, 'MongoDB insert failed');
  } finally {
    if (client) {
      await client.close();
    }
  }
};
