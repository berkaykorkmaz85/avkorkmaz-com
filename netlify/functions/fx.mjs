// Live USD/TRY forex selling rate from the CBRT (TCMB) daily bulletin, for the property calculators.
export const parse = (xml) => {
  const d = xml.match(/Tarih="(\d\d)\.(\d\d)\.(\d{4})"/);
  const usd = xml.match(/CurrencyCode="USD"[\s\S]*?<ForexSelling>([\d.]+)<\/ForexSelling>/);
  if (!d || !usd) return null;
  return { value: Number(usd[1]), date: `${d[3]}-${d[2]}-${d[1]}` };
};

export default async () => {
  try {
    const r = await fetch('https://www.tcmb.gov.tr/kurlar/today.xml', { signal: AbortSignal.timeout(5000) });
    const fx = r.ok ? parse(await r.text()) : null;
    if (!fx || !(fx.value > 0)) return new Response('{}', { status: 502 });
    return Response.json(fx, { headers: { 'Cache-Control': 'public, max-age=900', 'Netlify-CDN-Cache-Control': 'public, max-age=3600' } });
  } catch { return new Response('{}', { status: 502 }); }
};

export const config = { path: '/api/fx' };
