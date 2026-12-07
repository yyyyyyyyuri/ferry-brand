/**
 * Lock: a padlock. A body, a keyhole, and a sage shackle, which is where a
 * lock does its work. The nearer the pointer comes, the further the shackle
 * is drawn, on a spring; past a third of the way its short leg comes free of
 * the body. At rest it sits a little proud, so the lock already looks like
 * something that opens. The slider is how far the shackle draws.
 *
 * The pattern: the thick weight, for an object of two or three parts with no
 * fine detail. One block, one extruded outline, three tones and the accent;
 * a hit test on the rest pose, in screen distance from a point that never moves.
 */
const {
  Cam, block, clamp, extrude, fit, proj, rrect, spring, stepS,
  disposer, mk, pointer, poly, put, register, skin, solid,
} = HL;

const W = 46, D = 24, H = 38;             // the body
const T = 7, DEPTH = 7, LEG = 9, REST = 2; // the shackle: bar width, depth, straight leg, and how proud it sits at rest
const RO = 15, RI = RO - T, CX = W / 2, YF = D / 2 + DEPTH / 2;
const REACH = 120;                         // viewBox units: how near the pointer must come

/** The shackle's outline in its own plane, y = YF: long leg on the left, arch, short leg on the right, drawn up by `lift`. */
function shackle(lift) {
  const zc = H + LEG + lift, free = H + Math.max(0, lift - 0.34 * (LEG + RO)), pts = [];
  const arc = (r, from, to) => {
    for (let k = 0; k <= 14; k++) { const a = from + ((to - from) * k) / 14; pts.push([CX + r * Math.cos(a), YF, zc + r * Math.sin(a)]); }
  };
  pts.push([CX - RO, YF, H]);
  arc(RO, Math.PI, 0);
  pts.push([CX + RO, YF, free], [CX + RI, YF, free]);
  arc(RI, 0, Math.PI);
  pts.push([CX - RI, YF, H]);
  return pts;
}

function mount({ stage, svg, read }, value) {
  const bag = disposer();
  let draw = value;

  // Fitted to the shackle fully drawn, so nothing leaves the frame at the slider's far end.
  const C = Cam(45, 0.5, 3.1);
  fit(C, [[0, 0, 0], [W, D, 0], [W, 0, 0], [0, D, 0], [0, 0, H], [CX, YF, H + LEG + RO + 30]], 200, 164);
  const P = proj(C);

  const g = mk("g", {}, svg);
  put(solid(g), block(P, C, rrect(0, 0, W, D, 0.6, 2), 0, H));
  // the keyhole: a recess on the lit face, so it takes the deepest tone
  mk("path", { d: poly([[CX - 3, 13], [CX + 3, 13], [CX + 3, 24], [CX - 3, 24]].map(([x, z]) => P(x, D, z))), class: "deep" }, g);
  const bar = mk("g", {}, g);

  const lift = spring(REST), centre = P(CX, D / 2, H * 0.7);
  let drawn = NaN;
  const B = register(stage, (dt) => {
    const moving = stepS(lift, dt);
    if (lift.x !== drawn) { drawn = lift.x; skin(bar, extrude(P, C, shackle(lift.x), [0, -DEPTH, 0]), "acc"); }
    return moving;
  });
  bag.add(B.unregister);

  /** How near the pointer is, 1 on the lock and 0 at REACH, measured from a point on the rest pose. */
  let near = 0;
  function retarget() {
    lift.t = REST + (draw - REST) * near;
    read.textContent = near <= 0 ? "rest" : lift.t > 0.34 * (LEG + RO) ? "open" : "shut";
    B.wake();
  }

  bag.add(pointer(stage, {
    move: (p) => { near = clamp(1 - (Math.hypot(p[0] - centre[0], p[1] - centre[1]) - 30) / REACH, 0, 1); retarget(); },
    leave: () => { near = 0; retarget(); },
  }));
  bag.add(() => svg.replaceChildren());

  return {
    set: (v) => { draw = v; retarget(); },
    destroy: bag.dispose,
  };
}

hairline({
  name: "lock",
  weight: "thick",
  means: "A padlock whose shackle draws out as the pointer comes near, and drops back when it leaves.",
  rules: [1, 3, 4, 9],
  range: [10, 20, 30],
  tour: [[330, 250], [250, 190], [200, 150], null],
  mount,
});
