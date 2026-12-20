const htmlEntities = {
  '&': '&amp;',
  '<': '&lt;',
  '>': '&gt;',
};

/** Return an HTML greeting for the name in the user query parameter. */
exports.handler = async function handler(event) {
  const user = event.queryStringParameters?.user ?? '';
  const name = user.replace(/[&<>]/g, character => htmlEntities[character]);
  const greeting = name ? `Привет, ${name}!` : 'Привет!';

  return {
    statusCode: 200,
    headers: {
      'Content-Type': 'text/html; charset=UTF-8',
      'Access-Control-Allow-Origin': '*',
    },
    body: `<h1>${greeting}</h1>`,
  };
};
