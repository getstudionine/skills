<div align="center">

# App page skills

**Landing pages that behave like the app they sell.**

Three skills for Claude, from [studio nine](https://getstudionine.com). They hold the way our own app pages are designed, built and checked.

<img src="docs/pages.jpg" width="820" alt="Nine studio nine pages: a space station, a boat being screenshotted, loud amber, a meadow full of windows, warm paper, blue sky, selected text, a file finder and a pale landscape">

</div>

## The idea

The page for our menu bar cleaner is too loud until you press its button. The page for our screenshot app wants you to screenshot it. Each page lets you use the idea before you read about it.

These skills help Claude find that idea for *your* app, then build the page around it. They teach the method. They aren't a theme, so your page shouldn't look like ours.

## What's inside

| Skill | What it does |
|---|---|
| **app-page** | Finds the idea, look and headline, then builds the page. Comes with starter HTML, CSS, JavaScript and four open fonts |
| **live-demo** | Builds a small working version of your app's best moment, for the mouse, keyboard and touch |
| **page-check** | Finds broken links, missing tags, small text and leftovers, takes desktop and phone pictures, then reviews the page |

The pages are plain HTML, CSS and JavaScript with no build step. In a project that already uses a framework, Claude uses that instead.

## Install

In Claude Code:

```
/plugin marketplace add getstudionine/skills
/plugin install app-pages@studionine
```

Or copy the folders you want from `skills/` into `~/.claude/skills/`.

## Use

Ask in your own words:

- "Make a landing page for this app."
- "Our hero is a screenshot. Turn it into something people can try."
- "Check this page before I publish it."

Or call one by name: `/app-pages:app-page`, `/app-pages:live-demo`, `/app-pages:page-check`.

It works best inside your app's own folder, where Claude can read what the app does and how it looks.

## Example

Kettle is a made-up tea timer. Its page starts as clear water and takes the colour of the tea you steep. Open [`examples/kettle/index.html`](examples/kettle/index.html) in a browser to try it.

<img src="docs/kettle.jpg" width="820" alt="The Kettle page before and after steeping: the cup and the whole page have turned the colour of black tea">

## Good to know

- `page-check` runs two Python scripts on your computer. They need Python 3.9 or later, and the pictures need Chrome, Chromium, Edge or Brave. The checker never goes online; the picture script opens only the page you give it.
- Claude is told never to make up reviews, numbers or prices. Read the page before you publish it anyway.

## Licence

The skills and the example are [MIT](LICENSE): use them for anything, paid work included. The fonts are under the SIL Open Font License, included beside them. The studio nine name, logo, app icons and the pages in the picture above aren't part of the licence.
