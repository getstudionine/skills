---
name: app-page
description: Design and build a landing page for an app or software product in the studio nine style, where the page behaves like the product. Use when asked for an app page, product page, launch page or landing page for an app, tool, extension or SaaS, to redesign one that looks generic, or for a page "like studio nine". Plain HTML, CSS and JavaScript by default; also works inside an existing framework.
---

# App page

studio nine makes small Mac apps, and each has its own page. No two look alike, but all are made the same way:

**The page behaves like the app.** The page for a menu bar cleaner opens loud and cluttered, and goes quiet when you press its button. The page for a screenshot app says "Screenshot this." and lets you drag a selection over it. The page for a disk cleaner has a full disk you can clean. A visitor has used the idea before reading about it.

Your job is to find that for this product, then build a page around it.

## 1. Learn the product

Read the README, the code, the existing site and any screenshots before asking anything. You need:

- the one thing it does, in a sentence a friend would say
- the moment it feels good to use (a click, a drag, something disappearing)
- what it looks like: icon, colours, real interface
- facts: price, trial, supported systems, download link, privacy

Ask only for facts you can't find and can't leave out. Never make up a price, a review, a user count, a press quote or a feature. Leave the part out, or mark the gap clearly and tell the user.

## 2. Decide four things before writing code

Write these down in a few lines and show the user. If they asked you to just build it, carry on without waiting.

1. **Idea.** "The page is a ___ that you can ___." If the same sentence fits a competitor, keep looking.
2. **World.** One place or material the page is made from: a photograph, an hour of the day, paper, a loud colour, black space. Colours come out of it, not out of a palette generator. See [references/worlds.md](references/worlds.md).
3. **Headline.** Two to five words. It says the idea, not the category. See [references/writing.md](references/writing.md).
4. **Signature.** The one interactive thing in the first screen. Everything else on the page is quieter than this.

Test the idea: cover the logo. Could you still tell what the app does from the first screen? If not, go back to 1.

## 3. Build

Copy these into the project and start from them:

- `assets/page.html`: the skeleton, with head tags, sections and FAQ in place
- `assets/kit.css`: reset, type scale, buttons, nav, pricing, FAQ, phone layout. It has no look of its own; it takes everything from variables you set
- `assets/kit.js`: small helpers with no dependencies: reveal on scroll, press and hold, drag and drop, pinned scroll, copy button, toast
- `assets/fonts/`: Archivo, Inter, Geist Mono and Instrument Serif, all under the Open Font License. Take only the ones you use, with their OFL file

Put the page's own look in a separate `page.css` and its behaviour in `page.js`. In a project that already has a framework, components or a design system, use those and take the method from here, not the files.

Section order and markup are in [references/sections.md](references/sections.md). Build the signature first. If it isn't good, the rest won't save the page. For anything more than a small interaction, use the `live-demo` skill if it is installed.

## 4. House rules

**Look**
- One typeface does most of the work. A second is for one job only, such as labels or one accented word.
- Headlines are big and tight: `clamp(40px, 6vw, 96px)`, line height about 1, letter spacing about -0.04em. Body is 17px or more. Nothing is under 14px.
- One accent colour, used for the main button and the thing that matters. If three things are accented, none are.
- Each section gets its own layout, chosen for what it shows. A row of three icon cards is a last resort, once per page at most.
- Draw the product as it really is. Its interface on the page uses its real labels, sizes and colours.

**Don't**
- Purple and blue gradients on white, glowing blobs, glass cards with nothing behind them, emoji as icons, fake browser frames around stock pictures. These say that nobody decided anything.
- Fade in every block. Let one or two moments move, and keep the rest still.
- Copy a studio nine page. The worlds file shows how those decisions were made. The user's product needs its own, with its own name, icon and pictures.

**Always**
- Works with the keyboard, with visible focus. Anything you drag can also be clicked.
- `prefers-reduced-motion` turns movement off and still shows every result.
- Without JavaScript, all text can still be read.
- On a phone the page gets shorter, not just narrower. Remove demos that need a pointer, and links that point to them.
- Text contrast is at least 4.5:1, also over photographs.

## 5. Look at it, then fix it

Take pictures at 1440 and 390 pixels wide and look at them. The `page-check` skill has a script for this and one that finds broken links, missing tags and small text. Without it, use any browser you can control. Then ask:

- Is the headline the first thing you see, and the signature the second?
- Do two sections in a row have the same layout? Change one.
- What can go? Remove one thing.
- Use the signature with the mouse, the keyboard and a finger. Does each work?

Finish by telling the user what the idea is, where the files are, and which facts are still missing.
