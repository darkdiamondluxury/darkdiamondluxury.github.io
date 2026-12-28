// site-sinal: recebe do site os sinais de cada visita e do formulário de reserva (D11, pedido do Bruno, 08/12/2026).
// Sinais (POST, JSON):
//   { ev: "visita", sid, lang, path, title, ref, utm, utm_source, utm_medium, utm_campaign, tz, mobile }
//                                                                     -> nova linha em site_sessions (sem aviso: o aviso sai com o sinal "pessoa"); UTM: migração 0054
//   { ev: "pagina", sid }                                             -> conta mais uma página na mesma visita (sem aviso)
//   { ev: "form", sid, step, trip, name, phone, email }               -> começou/continua a reserva (1.º sinal: aviso "a preencher")
//   { ev: "pessoa", sid, por }                                        -> D21 (migração 0061): a visita teve um gesto verdadeiro (por: "gesto") ou
//                                                                        10 s com a página à vista (por: "tempo"); marca human_at uma só vez
//                                                                        e é aqui que sai o aviso "Visita ao site" (28/12/2026: só pessoas)
//   { ev: "feito", sid }                                              -> reserva enviada ou paga (deixa de poder ser "abandonada")
//   { ev: "evs", sid, e: [{ k, p, d }, ...] }                          -> eventos da visita em site_events (D17, migração 0053): k = tipo,
//                                                                        p = página, d = números ou códigos curtos (nunca o que se escreve)
// Privacidade: o IP só é usado aqui, para saber a cidade aproximada, e não é guardado. Robôs (Google, etc.) são ignorados.
// Quem escreve na base de dados é só esta função (chave de servidor). Os avisos saem pela tabela site_alerts (migração 0050).
// Sem JWT: o site é público. Publicar com: supabase functions deploy site-sinal --no-verify-jwt
const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "content-type, apikey, authorization",
  "Access-Control-Allow-Methods": "POST, OPTIONS"
};
const json = (b: unknown, s = 200) => new Response(JSON.stringify(b), { status: s, headers: { ...CORS, "content-type": "application/json" } });
const SB = Deno.env.get("SUPABASE_URL")!, SR = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const db = (path: string, init: RequestInit = {}) => fetch(`${SB}/rest/v1/${path}`, {
  ...init,
  headers: { apikey: SR, authorization: `Bearer ${SR}`, "content-type": "application/json", prefer: "return=representation", ...(init.headers || {}) }
});
const rpc = async (fn: string, args: Record<string, unknown> = {}) => {
  const r = await db(`rpc/${fn}`, { method: "POST", body: JSON.stringify(args) });
  return r.ok ? r.json() : null;
};

const BOT = /bot|crawl|spider|slurp|bingpreview|facebookexternalhit|embedly|quora link|whatsapp\/|skypeuripreview|headless|lighthouse|pagespeed|gtmetrix|pingdom|uptime|monitor|curl|wget|python|httpclient|axios|node-fetch|go-http|java\/|scrapy|semrush|ahrefs|mj12|dotbot|petal|yandex|baidu|bytespider|gptbot|claudebot|ccbot|perplexitybot|applebot|amazonbot/i;

const s = (v: unknown, n: number) => String(v ?? "").trim().slice(0, n);
const okSid = (v: unknown) => /^[a-z0-9-]{12,64}$/i.test(String(v ?? ""));

// D17 (21/12/2026): eventos da visita. Só tipos conhecidos; os dados são limpos aqui: números, sim/não e códigos curtos
// (letras, números, "-", "_", "."). Texto livre, emails, telefones ou nomes não passam.
const KINDS = new Set(["scroll", "seccao", "clique", "passo", "campo", "erro", "destino_livre", "pagamento_falhou", "saida", "faltou", "conheceu", "consentimento"]);
function cleanData(d: unknown): Record<string, unknown> {
  const out: Record<string, unknown> = {};
  if (!d || typeof d !== "object" || Array.isArray(d)) return out;
  for (const [k, v] of Object.entries(d as Record<string, unknown>).slice(0, 8)) {
    if (!/^[a-z]{1,8}$/.test(k)) continue;
    if (typeof v === "number" && Number.isFinite(v)) out[k] = Math.max(0, Math.min(Math.round(v), 86_400_000));
    else if (typeof v === "boolean") out[k] = v;
    else if (typeof v === "string" && /^[a-z0-9_.-]{1,30}$/i.test(v) && !/^\d{6,}$/.test(v)) out[k] = v;
  }
  return out;
}

/** De onde veio a pessoa, numa palavra que o Bruno percebe. */
function sourceOf(ref: string, utm: string): { source: string; host: string } {
  const u = utm.toLowerCase();
  let host = "";
  try { host = ref ? new URL(ref).hostname.replace(/^www\./, "") : ""; } catch { host = ""; }
  if (host.endsWith("darkdiamondluxury.pt") || host.endsWith("github.io")) host = "";
  const pick = (x: string) => {
    if (/google/.test(x)) return "Google";
    if (/bing/.test(x)) return "Bing";
    if (/instagram/.test(x)) return "Instagram";
    if (/facebook|fb\.com|^m\.me$/.test(x)) return "Facebook";
    if (/tiktok/.test(x)) return "TikTok";
    if (/linkedin|lnkd/.test(x)) return "LinkedIn";
    if (/chatgpt|openai/.test(x)) return "ChatGPT";
    if (/perplexity/.test(x)) return "Perplexity";
    if (/claude\.ai|anthropic/.test(x)) return "Claude";
    if (/gemini/.test(x)) return "Gemini";
    if (/whatsapp|wa\.me/.test(x)) return "WhatsApp";
    if (/tripadvisor/.test(x)) return "TripAdvisor";
    if (/duckduckgo/.test(x)) return "DuckDuckGo";
    if (/yahoo/.test(x)) return "Yahoo";
    if (/mail|outlook/.test(x)) return "Email";
    return "";
  };
  const fromUtm = u ? (pick(u) || utm.slice(0, 30)) : "";
  if (fromUtm) return { source: fromUtm, host };
  if (!host) return { source: "Direto", host };
  return { source: pick(host) || host, host };
}

/** Cidade e país aproximados a partir do IP (o IP não é guardado). Se falhar, usa o fuso horário do browser. */
async function geoOf(req: Request, tz: string): Promise<{ city?: string; region?: string; country?: string; country_name?: string }> {
  const ip = (req.headers.get("x-forwarded-for") || "").split(",")[0].trim();
  if (ip) {
    try {
      const ctl = new AbortController();
      const t = setTimeout(() => ctl.abort(), 2000);
      const r = await fetch(`https://get.geojs.io/v1/ip/geo/${encodeURIComponent(ip)}.json`, { signal: ctl.signal });
      clearTimeout(t);
      if (r.ok) {
        const g = await r.json();
        if (g && (g.city || g.country)) {
          return { city: s(g.city, 80) || undefined, region: s(g.region, 80) || undefined, country: s(g.country_code, 2).toUpperCase() || undefined, country_name: s(g.country, 80) || undefined };
        }
      }
    } catch { /* sem cidade: segue com o fuso horário */ }
  }
  const c = req.headers.get("cf-ipcountry");
  const city = tz.includes("/") ? tz.split("/").pop()!.replace(/_/g, " ") : "";
  return { city: city || undefined, country: c && c !== "XX" ? c : undefined };
}

const NAMES: Record<string, string> = { PT: "Portugal", ES: "Espanha", FR: "França", GB: "Reino Unido", US: "Estados Unidos", BR: "Brasil", DE: "Alemanha", IT: "Itália", NL: "Países Baixos", BE: "Bélgica", CH: "Suíça", IE: "Irlanda", CA: "Canadá" };

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json({ ok: true });
  const ua = req.headers.get("user-agent") || "";
  if (!ua || BOT.test(ua)) return json({ ok: true, ignored: "robot" });
  const b = await req.json().catch(() => ({})) as Record<string, unknown>;
  if (!okSid(b.sid)) return json({ ok: false }, 400);
  const sid = String(b.sid);
  const now = new Date().toISOString();
  const ev = String(b.ev || "");

  if (ev === "visita") {
    const co = await rpc("site_company");
    if (!co) return json({ ok: false }, 500);
    const { source, host } = sourceOf(s(b.ref, 500), s(b.utm, 60));
    const geo = await geoOf(req, s(b.tz, 60));
    const row = {
      sid, company_id: co, created_at: now, last_at: now,
      city: geo.city ?? null, region: geo.region ?? null, country: geo.country ?? null,
      country_name: geo.country_name ?? (geo.country ? NAMES[geo.country] ?? geo.country : null),
      source, referrer_host: host || null,
      landing: s(b.path, 200) || "/", landing_title: s(b.title, 120) || null,
      lang: s(b.lang, 5) || null, device: b.mobile ? "telemóvel" : "computador",
      utm_source: s(b.utm_source, 100).toLowerCase() || null, utm_medium: s(b.utm_medium, 100).toLowerCase() || null,
      utm_campaign: s(b.utm_campaign, 100).toLowerCase() || null
    };
    const ins = await db("site_sessions?on_conflict=sid", { method: "POST", headers: { prefer: "resolution=ignore-duplicates,return=representation" }, body: JSON.stringify(row) });
    // 28/12/2026 (pedido do Fábio): o aviso "Visita ao site" já não sai aqui. Sai quando a visita mostra ser de uma pessoa (sinal "pessoa").
    await ins.text().catch(() => "");
    return json({ ok: true });
  }

  // os outros sinais só mexem numa visita que já existe
  const look = `site_sessions?sid=eq.${sid}&select=id,company_id,pages,form_started_at,done_at,contact_name,contact_phone,contact_email,city,country_name,source,landing,landing_title,device`;
  const find = async () => { const c = await (await db(look)).json().catch(() => []); return Array.isArray(c) ? c[0] : null; };
  let v = await find();
  // o sinal "pessoa" pode chegar antes de a visita estar gravada (a cidade demora até 2 s): espera um pouco em vez de o perder
  for (let i = 0; !v && ev === "pessoa" && i < 3; i++) { await new Promise((r) => setTimeout(r, 1200)); v = await find(); }
  if (!v) return json({ ok: true, note: "visita desconhecida" });

  if (ev === "pagina") {
    await db(`site_sessions?id=eq.${v.id}`, { method: "PATCH", body: JSON.stringify({ pages: Math.min((v.pages || 1) + 1, 999), last_at: now }) });
    return json({ ok: true });
  }

  if (ev === "form") {
    if (v.done_at) return json({ ok: true });
    const t = (b.trip && typeof b.trip === "object") ? b.trip as Record<string, unknown> : {};
    const trip = {
      svc: s(t.svc, 60), to: s(t.to, 160), date: s(t.date, 10), time: s(t.time, 5),
      pax: s(t.pax, 3), car: s(t.car, 40), price: s(t.price, 40)
    };
    const patch: Record<string, unknown> = { last_at: now, form_step: Math.max(1, Math.min(7, Number(b.step) || 1)), trip };
    const name = s(b.name, 120), phone = s(b.phone, 40), email = s(b.email, 160);
    if (name) patch.contact_name = name;
    if (phone.replace(/\D/g, "").length >= 6) patch.contact_phone = phone;
    if (/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) patch.contact_email = email;
    const first = !v.form_started_at;
    if (first) patch.form_started_at = now;
    // só o primeiro sinal do formulário marca o início (dois sinais ao mesmo tempo não dão dois avisos)
    const up = await db(`site_sessions?id=eq.${v.id}${first ? "&form_started_at=is.null" : ""}`, { method: "PATCH", body: JSON.stringify(patch) });
    const changed = up.ok ? await up.json() : [];
    if (first && Array.isArray(changed) && changed.length) {
      await db("site_alerts", { method: "POST", body: JSON.stringify({ company_id: v.company_id, kind: "a_preencher", session_id: v.id, data: { city: v.city, country: v.country_name, trip } }) });
    }
    return json({ ok: true });
  }

  if (ev === "evs") {
    const list = Array.isArray(b.e) ? (b.e as unknown[]).slice(0, 40) : [];
    const rows = list.map((x) => {
      const o = (x && typeof x === "object") ? x as Record<string, unknown> : {};
      const kind = String(o.k || "");
      if (!KINDS.has(kind)) return null;
      return { session_id: v.id, company_id: v.company_id, at: now, kind, path: s(o.p, 200) || null, data: cleanData(o.d) };
    }).filter(Boolean);
    if (rows.length) {
      await db("site_events", { method: "POST", headers: { prefer: "return=minimal" }, body: JSON.stringify(rows) });
      await db(`site_sessions?id=eq.${v.id}`, { method: "PATCH", body: JSON.stringify({ last_at: now }) });
    }
    return json({ ok: true, n: rows.length });
  }

  if (ev === "pessoa") {
    // só a primeira marca conta; não diz que gesto foi
    const up = await db(`site_sessions?id=eq.${v.id}&human_at=is.null`, { method: "PATCH", body: JSON.stringify({ human_at: now, human_by: b.por === "tempo" ? "tempo" : "gesto" }) });
    const marked = up.ok ? await up.json() : [];
    // aviso "Visita ao site": uma vez por visita, só agora que se sabe que é uma pessoa
    if (Array.isArray(marked) && marked.length) {
      const mode = await rpc("site_push_mode", { co: v.company_id });
      if (mode === "cada") {
        await db("site_alerts", { method: "POST", body: JSON.stringify({ company_id: v.company_id, kind: "visita", session_id: v.id, data: { city: v.city, country: v.country_name, source: v.source, page: v.landing_title || v.landing, device: v.device } }) });
      }
    }
    return json({ ok: true });
  }

  if (ev === "feito") {
    await db(`site_sessions?id=eq.${v.id}`, { method: "PATCH", body: JSON.stringify({ done_at: now, last_at: now }) });
    return json({ ok: true });
  }
  return json({ ok: false }, 400);
});
