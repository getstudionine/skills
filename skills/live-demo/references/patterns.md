# Patterns

All of these use `kit.js` (`window.Kit`).

## State and draw

```js
const { $, $$ } = Kit;
const start = () => ({ free: 12.4, junk: [
  { id: "caches", name: "App caches", gb: 3.1, picked: true, gone: false },
  { id: "logs", name: "Logs", gb: 1.4, picked: false, gone: false },
] });
let s = start();

function draw() {
  $("[data-free]").textContent = s.free.toFixed(1);
  $$("[data-row]").forEach((row) => {
    const j = s.junk.find((x) => x.id === row.dataset.row);
    row.hidden = j.gone;
    $("input", row).checked = j.picked;
  });
}
function clean() {
  s.junk.filter((j) => j.picked && !j.gone).forEach((j) => { j.gone = true; s.free += j.gb; });
  draw();
}
$("[data-reset]").addEventListener("click", () => { s = start(); draw(); });
draw();
```

Use `textContent` for anything that comes from data or the reader, never `innerHTML`.

## Press and hold

For anything that deletes. A short click only shows the hint.

```html
<button class="btn hold" type="button" data-clean><span>Hold to move to Trash</span></button>
```
```js
Kit.hold($("[data-clean]"), { ms: 900, hint: "Press and hold to remove", done: clean });
```

## Drag, with a click that does the same

```html
<button class="chip" type="button" style="touch-action:none">Old installer.dmg</button>
<div class="bin">Trash</div>
```
```js
const bin = $(".bin");
$$(".chip").forEach((c) => Kit.drag(c, {
  targets: () => [bin],
  over: (t) => bin.classList.toggle("over", !!t),
  drop: () => toTrash(c),
  tap: () => toTrash(c),
}));
```

## A thing that refuses

The strongest way to show that something is safe. Let the reader try to do harm.

```js
const never = { "Photos Library": "Your photos stay where they are.", "macOS": "Your Mac needs that." };
function toTrash(chip) {
  const no = never[chip.textContent];
  $("[data-verdict]").textContent = no || "Moved to the Trash. You can put it back.";
  chip.classList.toggle("nope", !!no);
  chip.hidden = !no;
}
```

## Pinned scroll

The picture stays while its state moves with the scroll. Good for one change over time. Use it once per page.

```html
<section class="long"><div class="stay"><!-- the scene --></div></section>
```
```css
.long { height: 300vh; }
.stay { position: sticky; top: 0; height: 100svh; display: grid; place-items: center; overflow: hidden; }
.window { translate: calc((1 - var(--p)) * 40vw) 0; rotate: calc((1 - var(--p)) * 8deg); }
@media (prefers-reduced-motion: reduce) { .long { height: auto; } .stay { position: static; height: auto; } .window { translate: none; rotate: none; } }
```
```js
if (!Kit.calm) Kit.pin($(".long"), (p) => { $("[data-step]").textContent = p < .5 ? "Before" : "After"; });
```

## Two moods

One class changes every colour. The words should change too.

```js
const root = document.documentElement;
$("[data-mood]").addEventListener("click", (e) => {
  const quiet = root.classList.toggle("quiet");
  e.currentTarget.setAttribute("aria-pressed", quiet);
});
```

## Range that changes a preview

```html
<label for="mins">Minutes <output data-mins>4</output></label>
<input id="mins" type="range" min="1" max="10" value="4">
```
```js
$("#mins").addEventListener("input", (e) => { s.mins = +e.target.value; draw(); });
```

## An app window in CSS

Size everything in `em`, so one drawing works large in the hero and small further down.

```css
.win { font-size: 16px; border-radius: .8em; overflow: hidden; background: #1c1d20; color: #f2f2f3; box-shadow: 0 2em 5em -1.5em rgb(0 0 0 / .5), 0 0 0 1px rgb(255 255 255 / .1); }
.win-bar { display: flex; align-items: center; gap: .5em; height: 2.6em; padding: 0 1em; }
.win-bar i { width: .75em; height: .75em; border-radius: 50%; background: #ff5f57; }
.win-bar i + i { background: #febc2e; }
.win-bar i + i + i { background: #28c840; }
```

Only draw a window if the product really has one.

## Work only while it's seen

```js
let seen = false;
new IntersectionObserver(([e]) => { seen = e.isIntersecting; if (seen) loop(); }).observe(demo);
function loop() {
  if (!seen || document.hidden) return;
  // …draw one frame…
  requestAnimationFrame(loop);
}
document.addEventListener("visibilitychange", () => { if (seen) loop(); });
```
