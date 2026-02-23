import { fetchJSON } from "../lib/api";

export default async function Dashboard() {
  const base = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";
  const [top, picks, risk] = await Promise.all([
    fetchJSON<any[]>(`${base}/api/top`),
    fetchJSON<any[]>(`${base}/api/picks`),
    fetchJSON<any>(`${base}/api/risk`),
  ]);

  return (
    <main style={{ background: "#000", color: "#fff", minHeight: "100vh", padding: 24, fontFamily: "system-ui" }}>
      <h1 style={{ fontSize: 22, fontWeight: 800 }}>Crypto Intelligence PRO</h1>

      <div style={{ marginTop: 16, padding: 16, borderRadius: 14, border: "1px solid #222", background: "#0a0a0a" }}>
        <div style={{ color: "#aaa", fontSize: 12 }}>Rischio Mercato</div>
        <div style={{ fontSize: 18, marginTop: 6 }}>
          {risk?.risk_level ?? "—"}{" "}
          <span style={{ fontSize: 12, color: "#888" }}>(Fear&Greed: {risk?.fear_greed_value ?? "—"})</span>
        </div>
      </div>

      <section style={{ marginTop: 22 }}>
        <h2 style={{ fontSize: 16, fontWeight: 800 }}>Top 3–4 Opportunità</h2>
        <div style={{ display: "grid", gap: 10, marginTop: 10 }}>
          {picks.map((c) => (
            <div key={c.symbol} style={{ padding: 14, borderRadius: 14, border: "1px solid #222", background: "#0a0a0a" }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                <div style={{ fontSize: 16, fontWeight: 800 }}>{c.symbol}</div>
                <div style={{ padding: "6px 10px", borderRadius: 999, border: "1px solid #333", fontSize: 12 }}>
                  {c.signal} • {Math.round(c.total)}
                </div>
              </div>
              <div style={{ fontSize: 12, color: "#aaa", marginTop: 8 }}>
                Prezzo (€): {c.reasons_json?.price_eur ?? "—"} | 24h:{" "}
                {typeof c.reasons_json?.change_24h_pct === "number" ? c.reasons_json.change_24h_pct.toFixed(2) : "—"}%
              </div>
              <div style={{ fontSize: 12, marginTop: 8, lineHeight: 1.4 }}>
                <div style={{ color: "#aaa" }}>Motivo semplice:</div>
                <div>
                  • {c.reasons_json?.beginner?.orderbook ?? "—"}
                  <br />
                  • {c.reasons_json?.anti_fomo ?? "—"}
                </div>
              </div>
            </div>
          ))}
        </div>
      </section>

      <section style={{ marginTop: 26 }}>
        <h2 style={{ fontSize: 16, fontWeight: 800 }}>Classifica Top 10</h2>
        <div style={{ display: "grid", gap: 8, marginTop: 10 }}>
          {top.map((c) => (
            <div
              key={c.symbol}
              style={{ padding: 12, borderRadius: 14, border: "1px solid #222", background: "#0a0a0a", display: "flex", justifyContent: "space-between" }}
            >
              <div>{c.symbol}</div>
              <div style={{ color: "#aaa" }}>{c.signal} • {Math.round(c.total)}</div>
            </div>
          ))}
        </div>
      </section>

      <footer style={{ marginTop: 26, color: "#666", fontSize: 12 }}>
        Strumento di analisi e simulazione. Non è consulenza finanziaria. Nessuna garanzia di profitto.
      </footer>
    </main>
  );
}
