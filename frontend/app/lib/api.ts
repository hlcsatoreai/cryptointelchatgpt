export async function fetchJSON<T>(url: string): Promise<T> { const r = await fetch(url, { cache: 'no-store' }); if(!r.ok) throw new Error('API error'); return r.json(); }
