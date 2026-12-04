// Layout for the "Deliverable 3 – Country Clusters" tab, in the workbook's house style.
// buildD3(data) -> {html, tsv, widths, nrows}: one paste at A1 in Google Sheets' own
// clipboard format (merged cells, fills, fonts, wrapping, double borders, SPARKLINE bars).
// Runs in Node (preview) and in the sheet page (paste).
// Paste notes: Sheets ignores the <colgroup> widths (set them with "Resize column"),
// drops <br> line breaks (keep each cell's text on one line), and hides gridlines only
// via View > Show > Gridlines.
//
// House style, read from the country tabs, Deliverable 1 and the Workplan:
//   title bar      #434343 fill, white Montserrat 18 bold
//   section title  Archivo Black 18, #434343, "(n) Title"
//   table header   #434343 fill, white bold
//   category label #cc0000 fill, white bold
//   row label      #d9d9d9 fill, bold
//   grid           black double borders; gridlines hidden; column A narrow spacer
// Data colours stay inside that palette: grey ramp for magnitude, light red for "Low".
(function (root) {
  const INK = "#1f1f1f", INK2 = "#666666", DARK = "#434343", RED = "#cc0000";
  const LGREY = "#d9d9d9", LRED = "#f4cccc", WHITE = "#ffffff";
  const RAMP = ["#f3f3f3", "#efefef", "#d9d9d9", "#cccccc", "#b7b7b7", "#999999", "#666666", "#434343"];
  const GRID = "3px double #000000";
  const NCOL = 22; // A..V
  const WIDTHS = [16, 60, 275, 130, 60, 90, 72, 170, 140, 84, 84, 84, 84, 86,
                  74, 74, 74, 74, 74, 74, 74, 74];

  const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
    .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const st = o => Object.entries(o).filter(([, v]) => v != null && v !== "")
    .map(([k, v]) => `${k}:${v}`).join(";");
  const base = { overflow: "hidden", padding: "2px 6px 2px 6px", "vertical-align": "middle",
                 "font-family": "Montserrat", "font-size": "10pt", color: INK };
  const wrap = { "wrap-strategy": "4", "white-space": "normal", "word-wrap": "break-word" };
  const box = { border: GRID };

  function C(v, s = {}, span = 1, f = null) { return { v: v == null ? "" : String(v), s, span, f }; }
  const rows = [], heights = [];
  function row(cells, h = 21) {
    const out = [C("")];
    let n = 1;
    for (const c of cells) { out.push(c); n += c.span; }
    while (n < NCOL) { out.push(C("")); n++; }
    rows.push(out); heights.push(h);
  }
  const blank = (h = 10) => row([], h);
  const full = (v, s, h) => row([C(v, s, NCOL - 1)], h);
  const section = t => full(t, { "font-family": "Archivo Black", "font-size": "18pt", "font-weight": "bold", color: DARK }, 46);

  // styles
  const HEAD = { ...box, "background-color": DARK, color: WHITE, "font-weight": "bold", ...wrap, "vertical-align": "middle" };
  const HEADC = { ...HEAD, "text-align": "center" };
  const CAT = { ...box, "background-color": RED, color: WHITE, "font-weight": "bold", ...wrap };
  const LAB = { ...box, "background-color": LGREY, "font-weight": "bold", ...wrap };
  const CELL = { ...box };

  function ramp(v) { const i = Math.max(0, Math.min(7, Math.floor(v / 100 * 8))); return [RAMP[i], i >= 6 ? WHITE : INK]; }
  function lvl(x) {
    if (x === "High") return C("▲ High", { ...box, "background-color": LGREY, "font-weight": "bold", "text-align": "center" });
    if (x === "Low") return C("▼ Low", { ...box, "background-color": LRED, color: RED, "font-weight": "bold", "text-align": "center" });
    return C("Average", { ...box, color: INK2, "text-align": "center" });
  }

  function build(D) {
    rows.length = 0; heights.length = 0;
    const total = D.clusters.reduce((a, c) => a + c.n, 0);
    const [c1, c2, c3] = D.clusters;
    // ---- title bar
    full("Deliverable 3 – Country Clusters", { "background-color": DARK, color: WHITE, "font-size": "18pt", "font-weight": "bold" }, 45);
    full(`${total} African countries grouped by how mature their DeepTech ecosystem is and by what drives it. ` +
         `Built ${D.built} from the Table 1 evidence in the country tabs.`, { color: DARK, "font-style": "italic" }, 24);
    blank(8);
    // ---- (1) key findings
    section("(1) Key findings");
    const finds = [
      ["Three groups", `${c1.n} leading, ${c2.n} emerging and ${c3.n} nascent ecosystems. Maturity separates them far more clearly than who drives them.`],
      ["Drivers", `Leading ecosystems are strong on both state and market support. Nascent ones rely mostly on donors; in 8 of them no driver stands out.`],
      ["Research", `Research strength appears in all three groups, so it is shown as a column rather than used to form a group.`],
      ["Borderline", `Five countries sit on a group boundary and are marked ⚠ borderline in section (3). Treat their placement as provisional.`],
    ];
    for (const [k, t] of finds) row([C(k, CAT, 2), C(t, { ...CELL, ...wrap }, NCOL - 3)], 24);
    blank(12);
    // ---- (2) clusters
    section("(2) The three clusters");
    row([C("Cluster", HEAD, 2), C("Countries", HEADC), C("Maturity index (range of country scores)", HEADC, 3),
         C("Most common main driver", HEAD), C("What defines it", HEAD, 6), C("Members", HEAD, 8)], 36);
    for (const c of D.clusters) {
      const t = { ...CELL, ...wrap, "vertical-align": "top" };
      row([C(`${c.id}  ${c.name} — ${c.tag}`, { ...CAT, "vertical-align": "top", "font-size": "11pt" }, 2),
           C(c.n, { ...t, "font-size": "16pt", "font-weight": "bold", "text-align": "center" }),
           C(`${c.range[0]} – ${c.range[1]}`, { ...t, "font-size": "12pt", "font-weight": "bold", "text-align": "center" }, 3),
           C(c.driver, t), C(c.desc, t, 6), C(c.members.join(", "), t, 8)], 88);
    }
    blank(12);
    // ---- (3) countries
    section("(3) All 54 countries");
    full("Index: 0–100, compared with the other African countries.  Range: plausible spread of the index.  " +
         "Certainty: share of 10,000 simulations in which the country falls in this cluster, with the next most likely cluster in brackets; ⚠ = borderline (below 60%).  " +
         "Drivers: ▲ High / ▼ Low = clearly above / below the 54-country average; Research is shown for information only.  " +
         "Pillar shading: darker = stronger.", { color: DARK, ...wrap, "font-size": "9pt" }, 32);
    const G = { ...box, "background-color": LGREY, "font-weight": "bold", "text-align": "center", "font-size": "9pt" };
    row([C("", G, 3), C("Maturity index", G, 3), C("Cluster fit", G), C("What drives the ecosystem", G, 5),
         C("", G), C("Pillar scores (0–100)", G, 8)], 22);
    const HS = { ...HEADC, "font-size": "9pt" };
    row([C("Rank", HEADC), C("Country", HEAD), C("Region", HEAD), C("Index", HEADC), C("", HEAD), C("Range", HEADC),
         C("Certainty", HEAD), C("Main driver", HEAD), C("State", HS), C("Market", HS), C("Donor", HS), C("Research", HS),
         C("Evidence coverage", HS), C("R&D", HS), C("Talent", HS), C("Funding", HS), C("Startups", HS),
         C("Infra- structure", HS), C("Policy", HS), C("Market", HS), C("Support", HS)], 38);
    for (const c of D.clusters) {
      row([C(`${c.id}   ${c.name.toUpperCase()}  —  ${c.tag}  ·  ${c.n} countries  ·  index ${c.range[0]}–${c.range[1]}`,
             { ...CAT, "font-size": "10pt" }, NCOL - 1)], 26);
      for (const r of c.rows) {
        // left-aligned: Sheets turns a bare "98%" into a number, which would otherwise sit right
        let cert, cs = { ...CELL, "text-align": "left" };
        if (r.border) { cert = `⚠ ${r.own}%  (${r.sec[0]} ${r.sec[1]}%)`; cs = { ...cs, color: RED, "font-weight": "bold" }; }
        else if (r.sec) cert = `${r.own}%  (${r.sec[0]} ${r.sec[1]}%)`;
        else cert = `${r.own}%`;
        const drv = r.driver ? C(`${r.driver}  ·  ${r.dp}%`, CELL) : C("None stands out", { ...CELL, color: INK2, "font-style": "italic" });
        const pil = r.pil.map(v => { const [bg, fg] = ramp(v); return C(v, { ...box, "background-color": bg, color: fg, "text-align": "center" }); });
        row([C(r.rank, { ...CELL, color: INK2, "text-align": "center" }),
             C(r.country, LAB), C(r.region, CELL),
             C(r.index, { ...CELL, "font-weight": "bold", "font-size": "11pt", "text-align": "center" }),
             C(r.index, CELL, 1, `=SPARKLINE(${r.index},{"charttype","bar";"max",100;"color1","${DARK}";"empty","zero"})`),
             C(`${r.lo}–${r.hi}`, { ...CELL, color: INK2, "text-align": "center" }),
             C(cert, cs), drv, ...r.lv.map(lvl),
             C(`${r.cov}%`, { ...CELL, color: r.cov < 85 ? RED : INK, "font-weight": r.cov < 85 ? "bold" : "normal", "text-align": "center" }),
             ...pil], 22);
      }
    }
    blank(12);
    // ---- (4) how to read
    section("(4) How to read the numbers");
    const notes = [
      ["Maturity index", "Equal-weight average of 8 pillars (R&D, Talent, Funding, Startups, Infrastructure, Policy, Market, Support), each built from that pillar's Table 1 indicators. It ranks African countries against each other; it is not an absolute grade. Countries with the same index share a rank."],
      ["Range", "The 10th–90th percentile of the index across 10,000 simulations that vary every uncertain input (scorer disagreement, thin or old evidence, missing data), widened to include the index under the two alternative versions in section (5). It does not cover bias from countries being unevenly documented online."],
      ["Certainty", "Each country is placed in the cluster it falls in most often across the simulations. Below 60% = ⚠ borderline. The next most likely cluster is shown when it reaches 20%."],
      ["Main driver", "Which of state, market or donor support stands out most compared with the other countries, and how often it came first. If even the strongest is below the average country, none stands out."],
      ["Driver columns", "▲ High / ▼ Low = at least half a standard deviation above / below the 54-country average. Research was tested as a fourth driver and not used to form the clusters (section (5))."],
      ["Evidence coverage", "Share of the 40 indicators with verified evidence. Red = below 85%: treat the scores with more caution."],
    ];
    for (const [k, t] of notes)
      row([C(k, { ...LAB, "vertical-align": "top" }, 3), C(t, { ...CELL, ...wrap, "vertical-align": "top" }, NCOL - 4)], 36);
    blank(12);
    // ---- (5) robustness
    section("(5) How robust the clusters are");
    row([C("Check", HEAD, 3), C("Result", HEAD, 10), C("What it means", HEAD, 8)], 24);
    for (const [k, r, m] of D.robust)
      row([C(k, { ...LAB, "vertical-align": "top" }, 3),
           C(r, { ...CELL, ...wrap, "vertical-align": "top" }, 10),
           C(m, { ...CELL, ...wrap, "vertical-align": "top" }, 8)], 50);
    blank(12);
    full("Method note: deliverable3-method.md in the Deeptech OST project (and in the handbook repo, finalisation-2026-12/).", { color: INK2, "font-size": "9pt" }, 20);

    // ---- emit Sheets clipboard HTML + TSV
    let html = '<meta charset="utf-8"><google-sheets-html-origin><style type="text/css"><!--br {mso-data-placement:same-cell;}--></style>' +
      '<table xmlns="http://www.w3.org/1999/xhtml" cellspacing="0" cellpadding="0" dir="ltr" border="0" style="table-layout:fixed;font-size:10pt;font-family:Montserrat;width:0px;border-collapse:collapse;border:none">' +
      "<colgroup>" + WIDTHS.map(w => `<col width="${w}"/>`).join("") + "</colgroup><tbody>";
    const tsv = [];
    rows.forEach((r, i) => {
      html += `<tr style="height:${heights[i]}px">`;
      const line = [];
      for (const c of r) {
        const s = st({ ...base, ...c.s });
        const span = c.span > 1 ? ` colspan="${c.span}" rowspan="1"` : "";
        const f = c.f ? ` data-sheets-formula="${esc(c.f)}"` : "";
        html += `<td style="${s}"${span}${f}>${esc(c.v).replace(/\n/g, "<br>")}</td>`;
        line.push(c.f || c.v.replace(/\n/g, " "));
        for (let k = 1; k < c.span; k++) line.push("");
      }
      html += "</tr>";
      tsv.push(line.join("\t"));
    });
    html += "</tbody></table>";
    return { html, tsv: tsv.join("\n"), widths: WIDTHS, nrows: rows.length };
  }
  root.buildD3 = build;
  if (typeof module !== "undefined") module.exports = { buildD3: build };
})(typeof window !== "undefined" ? window : globalThis);
