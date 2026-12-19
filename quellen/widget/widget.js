// Lernkiste: Richtig/Falsch-Aussagen. Daten: widget-data.json aus dem Repo (quellen/make_widget_data.py).
const URL = "https://konstismile.github.io/Diff-1-Lernkarten/widget-data.json";
const SUBS = [{ id: "psy", name: "Psycho 2", c: "#A9C9B3" }, { id: "quer", name: "Querschnitt", c: "#A9BCDD" }, { id: "diff1", name: "Diff 1", c: "#C4B2D6" }];
const GROUND = "#1E2527", INK = "#E8EFEC", GRAY = "#E8EFECB3", SAGE = "#A9C9B3", PEACH = "#EDB59C", TRACK = "#E8EFEC26", N = 10;
const LIMIT = { small: 0, medium: 78, large: 100, extraLarge: 100, extraWide: 100 };   // Zeichen je Aussage, damit sie in die Größe passt
const LEFT = { maxWidth: "infinity", frameAlign: "leading" }, TOP = { maxWidth: "infinity", frameAlign: "topLeading" };
const root = { containerBackground: { linear: [GROUND, GROUND] }, tint: SAGE, color: INK, lineGap: 0, padding: 4, maxWidth: "infinity", maxHeight: "infinity" };
const dice = seed => () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const all = sub => storage.get("d_" + sub, []);
const fresh = (sub, f, seed) => {
  const a = all(sub).filter(x => x[2].length <= LIMIT[f] && x[2].split(" ").every(w => w.length <= (f === "medium" ? 24 : 22))), r = dice(seed % 2147483646 + 1);
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return { ids: a.slice(0, N).map(x => x[0]), pos: 0, score: 0, res: [] };
};
const round = ctx => ctx.state.r[ctx.state.sub] ?? fresh(ctx.state.sub, ctx.family, 7);
const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: INK, lineLimit: 1, ...o });
const gap = h => Spacer({ minLength: h, maxHeight: h });
const square = (sub, cur) => Button({ action: "setSub", args: { sub: sub.id } },
  ZStack({ width: 32, height: 32, label: sub.name + (sub.id === cur ? ", ausgewählt" : "") }, RoundedRectangle({ radius: 8, fill: sub.c, width: 32, height: 32, opacity: sub.id === cur ? 1 : 0.35 }), sub.id === cur ? Circle({ fill: GROUND, width: 8, height: 8 }) : null));
const pill = (label, c, v, h, icon, off) => Button({ action: "answer", args: { v }, hidden: off },
  ZStack({ height: h, maxWidth: "infinity", background: c, clip: "capsule", label }, icon ? Icon(icon, { font: 17, weight: "bold", color: GROUND }) : t(label, 15, "semibold", { color: GROUND })));
const again = h => Button({ action: "again" }, ZStack({ height: h, maxWidth: "infinity", background: INK, clip: "capsule" }, t("Neue Runde", 15, "semibold", { color: GROUND })));

widget = {
  layout: 2,
  initialState: { sub: "psy", r: {}, best: {} },
  refreshMinutes: 720,
  async load(ctx) {
    const res = await fetch(URL);
    if (!res.ok) throw new Error("HTTP " + res.status + " for widget-data");
    const d = await res.json();
    for (const s of SUBS) {
      if (!d[s.id] || !d[s.id].items || !d[s.id].items.length) throw new Error("empty widget-data " + s.id);
      storage.set("d_" + s.id, d[s.id].items);
    }
  },
  extraWide: ctx => widget.render(ctx),
  leftOut: { small: ["answer"] },
  actions: {
    answer(ctx, a) {
      const sub = ctx.state.sub, r = round(ctx), q = all(sub).find(x => x[0] === r.ids[r.pos]);
      if (!q || r.pos >= r.ids.length) return;
      const ok = (q[3] === 1) === a.v, score = r.score + (ok ? 1 : 0), pos = r.pos + 1;
      ctx.state.r[sub] = { ids: r.ids, pos, score, res: [...r.res, ok ? 1 : 0], last: { id: q[0], ok } };
      if (pos >= r.ids.length) ctx.state.best[sub] = Math.max(ctx.state.best[sub] ?? 0, score);
    },
    again(ctx) { ctx.state.r[ctx.state.sub] = fresh(ctx.state.sub, ctx.family, Math.floor(Math.random() * 2000000000)); },
    setSub(ctx, a) { ctx.state.sub = a.sub; },
  },
  render(ctx) {
    const f = ctx.family, s = ctx.state, sub = SUBS.find(x => x.id === s.sub) || SUBS[0], r = round(ctx), n = r.ids.length;
    const done = n > 0 && r.pos >= n, loading = n === 0, q = !done && !loading ? all(sub.id).find(x => x[0] === r.ids[r.pos]) : null;
    const last = r.res.length ? r.res[r.res.length - 1] : null, cnt = Math.min(r.pos + 1, n || N) + "/" + (n || N);
    const full = sub.name + " · " + (q ? q[1] : ""), src = !q ? sub.name : full.length <= (f === "medium" ? 24 : 40) ? full : q[1];
    const mark = Icon(last === 0 ? "x" : "check", { font: 13, weight: "bold", color: last === 0 ? PEACH : SAGE, hidden: last == null, label: last === 0 ? "Letzte Antwort falsch" : "Letzte Antwort richtig" });
    const end = (big, small, h) => VStack({ align: "leading", spacing: 2, height: h, ...TOP }, done ? [t(r.score + " von " + n, big, "bold", { accentable: true }), t("richtig · " + sub.name, small, "regular", { color: GRAY })] : t("Aussagen werden geladen", small, "regular", { color: GRAY, lineLimit: 2 }));
    const stmt = (font, lines, h, bold) => q ? t(q[2], font, bold ? "bold" : "semibold", { lineLimit: lines, height: h, ...TOP }) : end(font === 13 ? 28 : 34, 13, h);
    const buttons = (h, icons) => done ? again(h) : HStack({ spacing: 8 },
      pill("Richtig", SAGE, true, h, icons && "check", loading), pill("Falsch", PEACH, false, h, icons && "x", loading));
    const squares = row => (row ? HStack : VStack)({ spacing: 8 }, SUBS.map(x => square(x, sub.id)));
    const marks = () => ZStack({ height: 8, maxWidth: "infinity", label: r.score + " von " + r.res.length + " richtig" }, HStack({ spacing: 4, height: 8 }, Array.from({ length: N }, (_, i) => Capsule({ fill: r.res[i] === 1 ? SAGE : r.res[i] === 0 ? PEACH : TRACK, height: 8, maxWidth: "infinity" }))));
    const lq = r.last && all(sub.id).find(x => x[0] === r.last.id);
    const lastBox = () => t(lq ? (r.last.ok ? "Zuletzt: richtig" : "Zuletzt: falsch, es war " + (lq[3] === 1 ? "Richtig" : "Falsch")) : "Zuletzt: noch keine Antwort", 15, lq ? "semibold" : "regular", { color: lq ? (r.last.ok ? SAGE : PEACH) : GRAY, height: 24, ...LEFT });
    const stats = (big) => SUBS.map(x => {
      const c = all(x.id).length, b = s.best[x.id];
      return VStack({ align: "leading", spacing: big ? 8 : 8, height: big ? 88 : 56, ...LEFT },
        HStack({ spacing: 10 }, RoundedRectangle({ radius: 5, fill: x.c, width: 16, height: 16 }), t(x.name, big ? 17 : 15, "semibold", LEFT)),
        t(c + " Aussagen · Beste Runde " + (b == null ? "–" : b + "/" + N), big ? 15 : 13, "regular", { color: GRAY, ...LEFT }),
        big ? Progress({ value: b ?? 0, total: N, tint: x.c }) : null);
    });
    const main = () => VStack({ align: "leading", spacing: 0, maxWidth: "infinity" },
      HStack({ spacing: 8, height: 32 }, squares(true), Spacer(), mark, t(cnt, 17, "semibold", { color: sub.c })), gap(12),
      t(src, 15, "regular", { color: GRAY, height: 18, ...LEFT }), gap(6),
      stmt(q && q[2].length > 50 ? 17 : 20, q && q[2].length > 50 ? 6 : 4, 130), gap(12), lastBox(), gap(12), marks(), gap(12), buttons(44));

    if (f === "small") { const nx = SUBS[(SUBS.indexOf(sub) + 1) % SUBS.length];
      return VStack({ ...root, align: "leading", spacing: 0 }, t(sub.name, 15, "semibold", { color: sub.c, ...LEFT }), gap(10),
        done ? t(r.score + " von " + n + " richtig", 13, "regular", { color: GRAY, ...LEFT }) : null, t(done ? "Fertig" : cnt, 34, "bold", { accentable: true, ...LEFT }), gap(8),
        done ? again(36) : Button({ action: "setSub", args: { sub: nx.id } }, ZStack({ height: 36, maxWidth: "infinity", background: INK, clip: "capsule", label: "Fach wechseln zu " + nx.name }, t("Fach wechseln", 13, "semibold", { color: GROUND })))); }
    if (f === "medium") return HStack({ ...root, align: "center", spacing: 12 }, squares(false),
      VStack({ align: "leading", spacing: 0, maxWidth: "infinity", maxHeight: "infinity" },
        HStack({ spacing: 6, height: 16 }, t(src, 13, "regular", { color: GRAY, ...LEFT }), mark, t(cnt, 13, "semibold", { color: sub.c })), gap(4),
        stmt(q && q[2].length <= 48 ? 15 : 13, q && q[2].length <= 48 ? 3 : 4, 62), gap(8), buttons(32)));
    if (f === "large") return VStack({ ...root, align: "leading" }, main());
    if (f === "extraLarge") return VStack({ ...root, align: "leading", spacing: 0 }, main(), gap(16), stats(false));
    return HStack({ ...root, align: "top", spacing: 32 }, VStack({ align: "leading", maxWidth: "infinity" }, main()),
      VStack({ align: "leading", spacing: 0, maxWidth: "infinity" }, t("Fächer", 17, "semibold", { height: 32, ...LEFT }), gap(8), stats(true)));
  },
};
