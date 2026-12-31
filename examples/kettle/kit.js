// kit.js: small helpers for a page that behaves like the app it sells. No dependencies, no build step.
// Load it in <head> without defer, so the "js" class is there before the first paint. Then use window.Kit in page.js.
document.documentElement.classList.add("js");

window.Kit = (function () {
  "use strict";
  const $ = (q, el = document) => el.querySelector(q);
  const $$ = (q, el = document) => Array.from(el.querySelectorAll(q));
  // true when the reader asked for less motion: jump to the result instead of animating to it
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

  let toastTimer;
  function toast(text) {
    const t = $("[data-toast]");
    if (!t) return;
    t.textContent = text;
    t.classList.add("on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => t.classList.remove("on"), 2200);
  }

  // Runs step(p) with p from 0 to 1 over ms. Returns a function that stops it.
  function run(ms, step, done) {
    let start, raf;
    const frame = (t) => {
      start ??= t;
      const p = Math.min(1, (t - start) / ms);
      step(p);
      if (p < 1) raf = requestAnimationFrame(frame);
      else if (done) done();
    };
    raf = requestAnimationFrame(frame);
    return () => cancelAnimationFrame(raf);
  }

  // Press and hold, by pointer or by Space / Enter. A short click only explains what to do.
  function hold(btn, { ms = 900, done, hint = "Press and hold" }) {
    let stop = null, finished = false;
    const set = (p) => btn.style.setProperty("--p", p);
    const begin = () => {
      if (stop || btn.disabled) return;
      finished = false;
      stop = run(ms, set, () => { stop = null; finished = true; set(0); done(btn); });
    };
    const cancel = () => { if (stop) { stop(); stop = null; set(0); } };
    btn.addEventListener("pointerdown", (e) => { if (!e.button) { btn.setPointerCapture(e.pointerId); begin(); } });
    ["pointerup", "pointercancel", "lostpointercapture", "blur"].forEach((n) => btn.addEventListener(n, cancel));
    btn.addEventListener("keydown", (e) => { if (e.key === " " || e.key === "Enter") { e.preventDefault(); if (!e.repeat) begin(); } });
    btn.addEventListener("keyup", cancel);
    btn.addEventListener("click", () => { if (!finished) toast(hint); finished = false; });
    btn.addEventListener("contextmenu", (e) => e.preventDefault());
  }

  // Drag an element onto one of the targets. A click, Space or Enter calls tap, so it also works without dragging.
  // Give the element touch-action: none, and make it a <button> so it can take focus.
  function drag(el, { targets, over, drop, tap }) {
    let from = null, moved = false, hit = null;
    const under = (x, y) => targets().find((t) => {
      const r = t.getBoundingClientRect();
      return x >= r.left && x <= r.right && y >= r.top && y <= r.bottom;
    }) || null;
    const mark = (t) => { if (t !== hit) { hit = t; if (over) over(t); } };
    el.addEventListener("pointerdown", (e) => {
      if (e.button) return;
      from = { x: e.clientX, y: e.clientY }; moved = false;
      el.setPointerCapture(e.pointerId);
    });
    el.addEventListener("pointermove", (e) => {
      if (!from) return;
      const dx = e.clientX - from.x, dy = e.clientY - from.y;
      if (!moved && Math.hypot(dx, dy) < 5) return;
      moved = true;
      el.classList.add("drag");
      el.style.translate = `${dx}px ${dy}px`;
      mark(under(e.clientX, e.clientY));
    });
    const end = (dropped) => {
      if (!from) return;
      from = null;
      el.classList.remove("drag");
      el.style.translate = "";
      const t = hit;
      mark(null);
      if (dropped && moved && t) drop(t, el);
    };
    el.addEventListener("pointerup", () => end(true));
    el.addEventListener("pointercancel", () => end(false));
    el.addEventListener("click", () => { if (!moved && tap) tap(el); moved = false; });
  }

  // A tall section with a sticky child. Calls step(p), p from 0 to 1, as the reader scrolls through it, and sets --p.
  function pin(section, step) {
    let last = -1;
    const update = () => {
      const r = section.getBoundingClientRect(), room = r.height - innerHeight;
      const p = room > 0 ? Math.min(1, Math.max(0, -r.top / room)) : 1;
      if (p === last) return;
      last = p;
      section.style.setProperty("--p", p);
      if (step) step(p);
    };
    addEventListener("scroll", update, { passive: true });
    addEventListener("resize", update);
    update();
  }

  document.addEventListener("DOMContentLoaded", () => {
    // reveal: add class="rv" to a block
    const seen = new IntersectionObserver((all) => all.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add("in"); seen.unobserve(e.target); }
    }), { rootMargin: "0px 0px -8% 0px" });
    $$(".rv").forEach((e) => seen.observe(e));

    // copy: <button data-copy="text to copy">Copy</button>
    $$("[data-copy]").forEach((b) => b.addEventListener("click", async () => {
      const label = b.textContent;
      try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = "Copied"; }
      catch { toast("Couldn't copy. Select the text instead."); }
      setTimeout(() => { b.textContent = label; }, 1500);
    }));
  });

  return { $, $$, calm, toast, run, hold, drag, pin };
})();
