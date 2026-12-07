/**
 * Terrain: a field of 81 pillars on a rounded plinth. The pointer is projected
 * back onto the ground, and each pillar takes its height from its distance to
 * it, on its own spring. At rest the field is a dune with two rises. One pillar,
 * the dune's peak, is sage: the accent is fixed there and never follows the
 * pointer. A 3 × 3 dot mark rides the lid of the pillar under the pointer, or
 * the peak at rest. The slider is the radius, in cells.
 *
 * The pattern: the thin weight, and a continuous field. Springs, a falloff by
 * distance, a hit test on the ground plane (which never moves), a rest that is
 * a composition, and one shadow, the plinth's, under everything.
 */
const {
  Cam, block, cast, clamp, fit, proj, rrect, unproj, spring, stepS,
  flatDot, mk, place, pointer, put, register, disposer, solid,
} = HL;

const N = 9, CELL = 14, FOOT = 11, HMAX = 58, EXT = N * CELL, PB = 5;

/** The share of full height at u radii from the pointer: 1 → .31 at 42% → .09 at the edge and beyond. */
const falloff = (u) =>
  u <= 0 ? 1 : u <= 0.417 ? 1 - (u / 0.417) * 0.6875 : u <= 1 ? 0.3125 - ((u - 0.417) / 0.583) * 0.2185 : 0.094;

function mount({ stage, svg, read }, value) {
  const bag = disposer();
  const C = Cam(45, 0.5, 1.58);
  fit(C, [[-6, -6, 0], [EXT + 6, EXT + 6, 0], [EXT + 14, -6, 0], [-6, EXT + 6, 0], [0, 0, PB + HMAX * 0.75]], 200, 166);
  const P = proj(C);
  let R = value * CELL, over = null;

  const g = mk("g", {}, svg), cols = [];
  // The plinth stands on the ground, z 0 to PB, and throws the figure's one shadow; the pillars stand on it.
  const plinth = rrect(-6, -6, EXT + 6, EXT + 6, 1, 2);
  mk("path", { d: cast(P, plinth, 0, PB + 14), class: "shadow" }, g);
  put(solid(g), block(P, C, plinth, 0, PB));
  const peakAt = { i: 2, j: 6 };
  // Diagonal by diagonal from the back corner, so appending is painting back to front.
  for (let s = 0; s <= 2 * (N - 1); s++) for (let i = 0; i < N; i++) {
    const j = s - i;
    if (j < 0 || j >= N) continue;
    const u = i / (N - 1), v = j / (N - 1);
    const h0 = 4 + 25 * Math.exp(-((u - 0.22) ** 2 + (v - 0.74) ** 2) / 0.07) + 12 * Math.exp(-((u - 0.8) ** 2 + (v - 0.26) ** 2) / 0.035);
    const x0 = i * CELL + (CELL - FOOT) / 2, y0 = j * CELL + (CELL - FOOT) / 2;
    const ring = rrect(x0, y0, x0 + FOOT, y0 + FOOT, 0.5, 2);
    // the accent is given once, here, to the pillar that stands on the dune's peak
    const el = solid(g, i === peakAt.i && j === peakAt.j ? "acc" : "");
    cols.push({ i, j, h0, ring, sp: spring(h0, { eps: 0.04 }), el, drawn: NaN });
  }

  // The mark: a 3 × 3 of dots riding the lid of one pillar, moved in the paint
  // order to just after it, so the pillars in front still cover it.
  const mark = mk("g", {}, g), md = [];
  for (let k = 0; k < 9; k++) md.push(flatDot(mark, C, 0.55, k === 4 ? "dot" : "dot m"));
  const peak = cols.find((c) => c.i === peakAt.i && c.j === peakAt.j);
  const byCell = new Map();
  cols.forEach((c) => byCell.set(c.i + "," + c.j, c));
  let mc = null, want = peak;

  function drawMark() {
    if (want !== mc) { mc = want; mc.el.g.after(mark); }
    const cx = (mc.i + 0.5) * CELL, cy = (mc.j + 0.5) * CELL, h = Math.max(0.6, mc.sp.x);
    md.forEach((el, k) => place(el, P(cx + ((k % 3) - 1) * 2.5, cy + (Math.floor(k / 3) - 1) * 2.5, PB + h)));
  }
  // A pillar whose spring hasn't moved keeps its paths: most of the 81 are still on most frames.
  function drawCol(c) {
    const h = Math.max(0.6, c.sp.x);
    if (h === c.drawn) return;
    c.drawn = h;
    put(c.el, block(P, C, c.ring, PB, PB + h));
  }

  const B = register(stage, (dt) => {
    let m = false;
    for (const c of cols) { if (stepS(c.sp, dt)) m = true; drawCol(c); }
    drawMark();
    return m;
  });
  bag.add(B.unregister);

  function retarget() {
    for (const c of cols) {
      if (!over) { c.sp.t = c.h0; continue; }
      const dx = (c.i + 0.5) * CELL - over[0], dy = (c.j + 0.5) * CELL - over[1];
      c.sp.t = HMAX * falloff(Math.hypot(dx, dy) / R);
    }
    if (over) {
      const i = clamp(Math.floor(over[0] / CELL), 0, N - 1), j = clamp(Math.floor(over[1] / CELL), 0, N - 1);
      want = byCell.get(i + "," + j);
      read.textContent = `cell ${i}·${j}`;
    } else { want = peak; read.textContent = "rest"; }
    B.wake();
  }

  bag.add(pointer(stage, {
    move: (p) => { over = unproj(C, p[0], p[1], 0); retarget(); },
    leave: () => { over = null; retarget(); },
  }));
  bag.add(() => svg.replaceChildren());

  return {
    set: (v) => { R = v * CELL; if (over) retarget(); },
    destroy: bag.dispose,
  };
}

hairline({
  name: "terrain",
  weight: "thin",
  means: "A field of pillars rises under the pointer and falls off with distance.",
  rules: [1, 3, 4, 5],
  range: [1.5, 3, 5],
  tour: [[128, 150], [272, 150], [200, 206], null],
  mount,
});
