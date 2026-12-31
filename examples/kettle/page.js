// Kettle: one state, one draw(). Steeping changes --steep on <html>, and the cup, the menu bar and the page follow it.
(function () {
  "use strict";
  const { $, $$, calm, run } = Kit;
  const root = document.documentElement;
  const MINUTE = 2000; // a pretend minute, in milliseconds
  const words = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"];
  const teas = [
    { id: "black", name: "Black tea", short: "Black", min: 4, heat: 95, c: "#a4471a" },
    { id: "green", name: "Green tea", short: "Green", min: 2, heat: 75, c: "#a9b13a" },
    { id: "hibiscus", name: "Hibiscus", short: "Hibiscus", min: 6, heat: 100, c: "#c2274d" },
    { id: "chamomile", name: "Chamomile", short: "Chamomile", min: 5, heat: 95, c: "#e3a92b" },
  ];
  const s = { tea: teas[0], p: .3, on: false }; // someone already started this cup
  let stop = null;

  const set = (q, text) => $$(q).forEach((e) => { if (e.textContent !== text) e.textContent = text; });
  const minutes = (n) => n + (n === 1 ? " minute" : " minutes");

  function draw() {
    const left = Math.ceil(s.tea.min * 60 * (1 - s.p));
    const done = s.p === 1;
    root.style.setProperty("--steep", s.p.toFixed(4));
    root.style.setProperty("--tea", s.tea.c);
    set("[data-left]", done ? "Ready" : Math.floor(left / 60) + ":" + String(left % 60).padStart(2, "0"));
    set("[data-words]", words[s.tea.min] + (s.tea.min === 1 ? " minute." : " minutes."));
    set("[data-tag]", s.tea.min + " min");
    set("[data-name]", s.tea.name);
    set("[data-heat]", s.tea.heat + "°");
    set("[data-state]", done ? "Ready. Take the bag out." : s.on ? "Steeping" : s.p ? "Paused" : "Ready when you are");
    set("[data-go]", done ? "Fresh water" : s.on ? "Pour it out" : s.p ? "Keep steeping" : "Steep it");
  }
  const say = (text) => set("[data-said]", text);

  function empty() {
    if (stop) stop();
    stop = null; s.on = false; s.p = 0;
  }
  function finish() {
    stop = null; s.on = false; s.p = 1;
    draw();
    say("Your " + s.tea.name.toLowerCase() + " is ready.");
  }
  function pick(tea) {
    empty(); s.tea = tea;
    draw();
    say(tea.name + ": " + minutes(tea.min) + " at " + tea.heat + "°.");
  }

  $("[data-go]").addEventListener("click", () => {
    if (s.on || s.p === 1) { empty(); draw(); say("Clean cup."); return; }
    if (calm) { finish(); return; }
    s.on = true;
    say("Steeping. A minute takes two seconds here.");
    const from = s.p;
    stop = run(s.tea.min * MINUTE * (1 - from), (p) => { s.p = Math.min(from + (1 - from) * p, .9999); draw(); }, finish);
    draw();
  });

  teas.forEach((tea) => {
    const label = document.createElement("label"), radio = document.createElement("input"), dot = document.createElement("i");
    radio.type = "radio"; radio.name = "tea"; radio.value = tea.id; radio.checked = tea === s.tea;
    radio.addEventListener("change", () => pick(tea));
    label.style.setProperty("--c", tea.c);
    label.append(radio, dot, tea.short);
    $("[data-teas]").append(label);

    const row = document.createElement("div"), name = document.createElement("label"), range = document.createElement("input"), out = document.createElement("output");
    row.className = "row"; row.style.setProperty("--c", tea.c);
    range.type = "range"; range.id = "min-" + tea.id; range.min = 1; range.max = 10; range.value = tea.min;
    name.htmlFor = out.htmlFor = range.id;
    name.textContent = tea.name;
    const show = () => { range.style.setProperty("--at", (tea.min - 1) / 9 * 100 + "%"); out.textContent = tea.min + " min · " + tea.heat + "°"; range.setAttribute("aria-valuetext", minutes(tea.min)); };
    range.addEventListener("input", () => { tea.min = +range.value; show(); radio.checked = true; pick(tea); });
    show();
    row.append(name, range, out);
    $("[data-shelf]").append(row);
  });
  draw();
})();
