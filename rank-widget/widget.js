// Rank tracker: For Honor Dominion, For Honor Duels, Overwatch DPS. Tap + or - after a promotion or a demotion.
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o });
  return { ground, well, ink, gray, accent, muted, t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } }; };

const DAY = 86400000;
const dayAt = (year, month, day) => Date.UTC(year, month - 1, day) / DAY;
const FORMATS = new Map(), formatOf = (locale, options) => { const key = locale + JSON.stringify(options); if (!FORMATS.has(key)) FORMATS.set(key, new Intl.DateTimeFormat(locale, options)); return FORMATS.get(key); };
const dayOf = (when, zone) => {
  if (typeof when === "string" && /^\d{4}-\d{2}-\d{2}([T ][\d:.]+)?$/.test(when)) return dayAt(+when.slice(0, 4), +when.slice(5, 7), +when.slice(8, 10));
  if (typeof when === "number" && Math.abs(when) < 1e7) return when;
  const date = new Date(typeof when === "number" && when >= 1e9 && when < 4e9 ? when * 1000 : when ?? NaN), p = {};
  if (isNaN(date)) return NaN;
  for (const { type, value } of formatOf("en-US", { timeZone: zone, year: "numeric", month: "numeric", day: "numeric" }).formatToParts(date)) p[type] = +value;
  return dayAt(p.year, p.month, p.day);
};
const midnights = (now, n = 3) => Array.from({ length: n }, (_, i) => { const d = new Date(now); return { at: new Date(d.getFullYear(), d.getMonth(), d.getDate() + i + 1).getTime() + 1000, state: {} }; });

const P = (light, dark) => ({ light, dark });
const INK = "#F2F3F5", GRAY = "#F2F3F5B3", MUTED = "#F2F3F58C", PLATE_INK = "#121418", WELL = P("#2A2E37", "#252830");
const UP = "#34C77B", DOWN = "#FF7070", LEFT = { maxWidth: "infinity", frameAlign: "leading" };
const { t, second, root: base } = system({ ground: P("#16181E", "#0E0F13"), well: WELL, ink: INK, gray: GRAY, accent: UP, muted: MUTED });

// Tier metals. Each rank tier gets its own plate color.
const COLOR = { Bronze: "#C8834A", Silver: "#B4BECB", Gold: "#E8B93C", Platinum: "#5CC8D0", Emerald: "#34C77B", Diamond: "#6A9BFF", Master: "#B48CFF", Grandmaster: "#FF7A66", Champion: "#FF8FD0" };
// A ladder, lowest first: each tier from division 5 up to 1, then the tiers with no divisions.
const rungs = (tiers, tops = []) => [...tiers.flatMap(tier => [5, 4, 3, 2, 1].map(n => ({ name: tier + " " + n, tier }))), ...tops.map(tier => ({ name: tier, tier }))];
const FH = rungs(["Bronze", "Silver", "Gold", "Platinum", "Diamond"], ["Master", "Grandmaster"]);
const OW = rungs(["Bronze", "Silver", "Gold", "Platinum", "Emerald", "Diamond", "Master", "Grandmaster", "Champion"]);
const MODES = [
  { game: "For Honor", mode: "Dominion", icon: "flag", ladder: FH },
  { game: "For Honor", mode: "Duels", icon: "sword", ladder: FH },
  { game: "Overwatch", mode: "DPS", icon: "crosshair", ladder: OW },
];
const START = [7, 6, 22];   // Silver 3, Silver 4, Emerald 3

widget = {
  layout: 2,
  initialState: { at: START, moves: [] },   // at: the rung of each mode. moves: the newest first
  refreshMinutes: 720,
  timeline(ctx) { return midnights(ctx.now); },
  actions: {
    move(ctx, a) {
      const s = ctx.state, m = a?.m ?? 0, d = a?.d > 0 ? 1 : -1, i = s.at[m] + d;
      if (i < 0 || i >= MODES[m].ladder.length) return;
      const at = [...s.at]; at[m] = i; ctx.state.at = at;
      ctx.state.moves = [{ m, i, d, t: ctx.now }, ...s.moves].slice(0, 37);
    },
  },
  leftOut: { small: ["move"] },
  render(ctx) {
    const s = ctx.state, f = ctx.family, W = ctx.width - 40, H = ctx.height - 40, today = dayOf(ctx.now, ctx.timeZone);
    const rung = (m, i) => MODES[m].ladder[i];
    // The plate: the tier's metal, with the game's mark on it.
    const plate = (m, i, size, font) => Icon(MODES[m].icon, { font, style: "fill", color: PLATE_INK, width: size, height: size, background: COLOR[rung(m, i).tier], cornerRadius: Math.round(size / 3.5), label: MODES[m].game + ", " + rung(m, i).tier });
    const step = (m, d) => Button({ action: "move", args: { m, d }, hidden: d > 0 ? s.at[m] >= MODES[m].ladder.length - 1 : s.at[m] <= 0 },
      Icon(d > 0 ? "plus" : "minus", { label: (d > 0 ? "Rank up, " : "Rank down, ") + MODES[m].mode, font: 17, weight: "semibold", color: INK, width: 32, height: 32, background: WELL, cornerRadius: 10 }));
    const steps = m => HStack({ spacing: 8, margin: { trailing: -4 } }, step(m, -1), step(m, 1));
    const next = (m, i) => { const L = MODES[m].ladder; for (let j = i + 1; j < L.length; j++) if (L[j].tier !== L[i].tier) return L[j].tier + " in " + (j - i);
      return i < L.length - 1 ? L[L.length - 1].name + " in " + (L.length - 1 - i) : "Top rank"; };
    const delta = m => s.moves.reduce((n, e) => n + (e.m === m && dayOf(e.t, ctx.timeZone) === today ? e.d : 0), 0);
    const meta = m => { const d = delta(m); return next(m, s.at[m]) + (d ? " · " + (d > 0 ? "+" : "−") + Math.abs(d) + " today" : ""); };
    // The whole ladder as 1 bar: how far up this mode is.
    const bar = (m, w, h = 10) => { const L = MODES[m].ladder, i = s.at[m];
      return ZStack({ align: "leading", clip: "capsule", width: w, height: h }, Capsule({ fill: { color: INK, opacity: 0.15 }, width: w, height: h }), Rectangle({ fill: COLOR[L[i].tier], width: Math.max(h, (i + 1) / L.length * w), height: h })); };
    const band = (m, w) => { const L = MODES[m].ladder, i = s.at[m];
      return VStack({ spacing: 6, width: w },
        HStack({ spacing: 12, height: 54 }, plate(m, i, 44, 28), VStack({ align: "leading", spacing: 2, ...LEFT }, second(MODES[m].game + " · " + MODES[m].mode, 15), t(L[i].name, 28, "bold", { minScale: 0.7, contentTransition: "numericText", accentable: true })), steps(m)),
        bar(m, w),
        HStack({ spacing: 8 }, second(meta(m), 13, LEFT), t(L[L.length - 1].tier, 13, "regular", { color: MUTED, fixedSize: true }))); };
    // Moves: the newest first, then the ranks the tracker started at.
    const fmt = formatOf(ctx.locale, { month: "short", day: "numeric", timeZone: ctx.timeZone });
    const items = [...s.moves, ...START.map((i, m) => ({ m, i, d: 0, t: 0 }))];
    const row = h => e => HStack({ spacing: 12, height: h, maxWidth: "infinity" }, plate(e.m, e.i, 28, 17),
      VStack({ align: "leading", spacing: 6, ...LEFT }, t(rung(e.m, e.i).name, 15, "semibold"), second(MODES[e.m].mode + " · " + (e.t ? fmt.format(e.t) : "start"), 15)),
      Icon(e.d < 0 ? "arrow-down" : "arrow-up", { font: 17, weight: "bold", color: e.d < 0 ? DOWN : UP, label: e.d < 0 ? "Down" : "Up", hidden: !e.d }));
    const moves = room => { const k = Math.max(1, Math.min(Math.floor((room - 32) / 56), items.length)), h = Math.min(64, (room - 32) / k);
      return List({ id: "moves", spacing: 0 }, Header({ height: 32 }, t("Rank moves", 17, "semibold", { minScale: 0.8, ...LEFT })), items.map(row(h))); };

    if (f === "small") return VStack({ ...base, spacing: 8 }, [0, 1, 2].map(m => { const i = s.at[m];
      return HStack({ spacing: 8, height: 35, maxWidth: "infinity" }, plate(m, i, 28, 17), VStack({ align: "leading", spacing: 4, ...LEFT }, t(rung(m, i).name, 13, "semibold", { contentTransition: "numericText" }), second(MODES[m].mode, 13))); }));
    // Medium: 3 rows. Each starts with a tag in its tier metal that names the mode, then the rank, then - and +.
    if (f === "medium") { const w = W - 84 - 24 - 72 + 4;
      return VStack({ ...base, spacing: 7 }, [0, 1, 2].map(m => { const i = s.at[m];
        return HStack({ spacing: 12, height: 36, maxWidth: "infinity" },
          t(MODES[m].mode, 13, "semibold", { color: PLATE_INK, width: 84, height: 36, padding: { horizontal: 10 }, background: COLOR[rung(m, i).tier], cornerRadius: 10, margin: { leading: -4 } }),
          VStack({ align: "leading", spacing: 4, width: w }, t(rung(m, i).name, 20, "bold", { minScale: 0.75, contentTransition: "numericText", accentable: true, ...LEFT }), bar(m, w, 6)), steps(m)); })); }
    const bands = w => VStack({ spacing: 0, width: w, maxHeight: "infinity" }, band(0, w), Spacer({ minLength: 16 }), band(1, w), Spacer({ minLength: 16 }), band(2, w));
    if (f === "large") return VStack({ ...base, spacing: 0 }, bands(W));
    if (f === "extraWide") { const w = (W - 32) / 2; return HStack({ ...base, spacing: 32, align: "top" }, bands(w), VStack({ width: w, maxHeight: "infinity" }, moves(H))); }
    return VStack({ ...base, spacing: 12 }, VStack({ spacing: 12, width: W }, band(0, W), band(1, W), band(2, W)), moves(H - 3 * 92 - 36));
  },
  extraWide: ctx => widget.render(ctx),
};
