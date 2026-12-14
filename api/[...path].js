// GIXSS GLORY — Vercel -> Pterodactyl API bridge
// Configure BACKEND_URL in Vercel Project Settings > Environment Variables.
export default async function handler(req, res) {
  const base = (process.env.BACKEND_URL || '').trim().replace(/\/+$/, '');
  if (!base) {
    res.status(503).json({ ok: false, error: 'Backend belum dikonfigurasi. Tambahkan BACKEND_URL di Vercel.' });
    return;
  }
  if (!/^https?:\/\//i.test(base)) {
    res.status(500).json({ ok: false, error: 'BACKEND_URL harus diawali http:// atau https://' });
    return;
  }
  const incoming = req.url || '/api';
  const target = base + incoming;
  const headers = new Headers();
  for (const [key, value] of Object.entries(req.headers || {})) {
    if (value == null || ['host', 'connection', 'content-length', 'transfer-encoding'].includes(key.toLowerCase())) continue;
    if (Array.isArray(value)) headers.set(key, value.join(', '));
    else headers.set(key, String(value));
  }
  headers.set('x-forwarded-host', req.headers.host || '');
  headers.set('x-forwarded-proto', 'https');
  const init = { method: req.method, headers, redirect: 'manual' };
  if (!['GET', 'HEAD'].includes(req.method)) {
    const chunks = [];
    for await (const chunk of req) chunks.push(Buffer.isBuffer(chunk) ? chunk : Buffer.from(chunk));
    if (chunks.length) init.body = Buffer.concat(chunks);
  }
  try {
    const upstream = await fetch(target, init);
    res.statusCode = upstream.status;
    upstream.headers.forEach((value, key) => {
      if (['transfer-encoding', 'connection', 'content-encoding'].includes(key.toLowerCase())) return;
      res.setHeader(key, value);
    });
    // Preserve multiple Set-Cookie headers when supported by the Node runtime.
    const cookies = upstream.headers.getSetCookie?.();
    if (cookies && cookies.length) res.setHeader('set-cookie', cookies);
    const body = Buffer.from(await upstream.arrayBuffer());
    res.end(body);
  } catch (error) {
    res.status(502).json({ ok: false, error: 'Backend Pterodactyl tidak dapat dijangkau.', detail: String(error?.message || error) });
  }
}
