const dateFormatter = new Intl.DateTimeFormat('en-GB', {
  timeZone: 'Europe/Moscow',
  day: '2-digit',
  month: '2-digit',
  year: 'numeric',
});

/** Return today's date or reverse a lowercase Latin path segment. */
exports.handler = async function handler(event) {
  const pathParams = event.pathParams || {};
  const responseHeaders = { 'Access-Control-Allow-Origin': '*' };

  if (typeof pathParams.date === 'string') {
    const parts = Object.fromEntries(
      dateFormatter.formatToParts(new Date()).map(({ type, value }) => [type, value])
    );
    const currentPath = `${parts.day}${parts.month}${parts.year.slice(-2)}`;

    if (pathParams.date !== currentPath) {
      return { statusCode: 404, headers: responseHeaders, body: 'Not found' };
    }

    return {
      statusCode: 200,
      headers: { ...responseHeaders, 'Content-Type': 'application/json' },
      body: JSON.stringify({
        date: `${parts.day}-${parts.month}-${parts.year}`,
        login: '1155283',
      }),
    };
  }

  if (typeof pathParams.value === 'string' && /^[a-z]+$/.test(pathParams.value)) {
    return {
      statusCode: 200,
      headers: { ...responseHeaders, 'Content-Type': 'text/plain; charset=UTF-8' },
      body: pathParams.value.split('').reverse().join(''),
    };
  }

  return { statusCode: 404, headers: responseHeaders, body: 'Not found' };
};
