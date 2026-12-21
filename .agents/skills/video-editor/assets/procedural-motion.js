/* Small optional helpers for original GSAP and Canvas scene code. */
(function (root) {
  'use strict';

  function seeded(seed) {
    let state = seed >>> 0;
    return () => {
      state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
      return state / 4294967296;
    };
  }

  function burst(seed, count, spread) {
    const random = seeded(seed);
    return Array.from({ length: count }, () => ({
      angle: random() * Math.PI * 2,
      distance: (0.35 + random() * 0.65) * spread,
      radius: 1 + random() * 3,
    }));
  }

  // The caller owns canvas clearing and layer order. Drawing depends only on
  // progress so seeking, replay and parallel capture produce the same state.
  function drawBurst(ctx, particles, x, y, progress, color) {
    if (progress <= 0 || progress >= 1) return;
    const travel = 1 - (1 - progress) ** 3;
    ctx.save();
    ctx.fillStyle = color;
    ctx.globalAlpha *= (1 - progress) ** 2;
    for (const particle of particles) {
      const px = x + Math.cos(particle.angle) * particle.distance * travel;
      const py = y + Math.sin(particle.angle) * particle.distance * travel;
      ctx.beginPath();
      ctx.arc(px, py, particle.radius, 0, 2 * Math.PI);
      ctx.fill();
    }
    ctx.restore();
  }

  root.ZenaraMotion = Object.freeze({ seeded, burst, drawBurst });
})(globalThis);
