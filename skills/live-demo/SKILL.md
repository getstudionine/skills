---
name: live-demo
description: Build a small working version of an app's main feature inside a web page, in plain HTML, CSS and JavaScript, so visitors can try it before they download. Use when asked for an interactive demo, a try-it-now section, a playable hero, a fake app window, or to replace a screenshot or video on a landing page with something people can use.
---

# Live demo

A live demo is the product's best ten seconds, working inside the page. It isn't the whole app and it isn't an animation: the reader does something and it answers.

## 1. Pick the moment

Write one sentence: "The reader does **X**, and **Y** happens." One action, one result, both visible at once.

- Cleaner: hold the button, and the disk bar gets emptier.
- Screenshot tool: drag over the page, and get a real capture card.
- Duplicate finder: press Find, and pairs light up with one marked to keep.
- Safety: drag the Photos library to the Trash, and it refuses.

If it needs instructions, it's too big. Cut it down until a label of five words is enough.

## 2. Copy the real thing

Read the app's source or its screenshots. Use its real labels, order, sizes, corner radius, colours, timing and rules. If the app asks you to press and hold before deleting, so does the demo. A demo that is nicer than the app disappoints people later.

Pretend data must be believable and harmless: `Invoice 0412.pdf`, `App caches, 3.1 GB`. No real people's names, no real companies' data, no logos you don't have the right to use. Numbers must add up: if 3.1 GB goes, free space rises by 3.1.

## 3. Build it

1. **State first.** One object holds everything. One `draw()` turns it into the page. Events change the state, then call `draw()`. This is what makes undo and reset simple.
2. **Start from something interesting.** The first view is already full, messy or halfway done. Never an empty box.
3. **Real controls.** `<button>`, `<input type="range">`, `<input type="checkbox">`. They bring keyboard and screen reader support with them.
4. **Always a way back.** Undo, Put back or Start again. People press things twice.
5. **Let it reach the page.** The best demos change something outside their box: a counter in the nav, the background, the headline. Then the whole page is the demo.

`assets/kit.js` has the hard parts: `Kit.hold`, `Kit.drag`, `Kit.pin`, `Kit.run`, `Kit.toast`, `Kit.calm`. Load it in `<head>` without `defer`. Patterns with code are in [references/patterns.md](references/patterns.md). In React, Vue or Svelte, keep the state idea and write it the framework's way.

## 4. Rules

- **Never trap the page.** No taking over the scroll wheel, no blocked zoom or text selection outside the demo. `touch-action: none` goes only on the thing being dragged.
- **Don't start by itself with sound, and don't loop for ever.** One short hint movement is enough. Stop work when the demo is off screen or the tab is hidden.
- **Keyboard and touch both work.** Everything dragged can also be clicked. If a demo makes no sense on a phone, hide it there and show the result as a still.
- **Reduced motion** jumps to the result. It never removes the result.
- **Say what changed** in an element with `role="status"`, for people who can't see it.
- **No JavaScript** still leaves a sentence that says what the demo shows, and hides controls that would do nothing.
- **Light.** No library for one interaction. Animate `transform` and `opacity`. Aim for under 30 KB of script.
- **It stays on the page.** Nothing the reader types or drops leaves the browser. If they can drop real files, say so in the demo.

## 5. Try to break it

- Click everything twice, fast. Let go of the mouse outside the window in the middle of a drag.
- Press Tab all the way through and use it with only the keyboard.
- Use it at 390 pixels wide.
- Turn on reduced motion and use it again.
- Finish it, then start again without reloading.

Report which of these you ran and what happened. If you couldn't try something, such as a real phone, say so.
