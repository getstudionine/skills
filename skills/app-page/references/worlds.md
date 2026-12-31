# Worlds

How the studio nine pages got their look. Read these for the reasoning: product, then idea, then world, then colours. Borrow the reasoning freely. Don't hand someone the same page with another name on it.

| Product | Idea: the page is… | World | Type |
|---|---|---|---|
| Menu bar cleaner | …too loud, until you press the button | Flat amber with black icons piling up; then dark and still | Archivo, very wide and heavy; turns light and normal width when quiet |
| Screenshot tool | …something to take a screenshot of | One photograph of a boat on teal water. Every colour is picked from it | Archivo semibold, very tight, almost the full width |
| Disk cleaner | …a full disk you can clean | Near-black with a faint shelf grid; one warm red | Archivo condensed, black, capitals |
| Dock replacement | …a space station with a real dock | Black space, one white station, one warm light | Archivo, light and thin |
| Window manager | …a messy desk that tidies up as you scroll | A meadow at dusk with app windows floating in it; black glass below | Archivo, wide |
| Calendar and notes | …one day, from morning to night | Warm paper. Sections are hours; the sky changes as you scroll | Inter, with one word in Instrument Serif italic |
| Text selection tool | …a headline with part of it selected | Cool paper, ink, and the blue of selected text. Nothing else | Archivo semibold |
| File finder | …the app itself, running in the page | One soft blue taken from the app window | Archivo, one very large line |
| Notch app | …hung from a notch, like the app | Blue sky and hills. The nav is a notch that opens when you point at it | Inter heavy, one serif italic line |

## Patterns in that list

- **The nav can be the app.** The notch app's nav is a notch. The disk cleaner's nav has a meter of the space you've freed on the page.
- **Type carries the mood.** The loud page has type 122% wide and very heavy. Press the button and the same words become light and normal width. A variable font can do this with `font-weight` and `font-stretch`.
- **One photograph can be the whole palette.** Pick the darkest, the lightest and the odd one out. The odd one is the accent.
- **Colour is flat more often than not.** One full, confident background beats five soft gradients.
- **Two moods, one set of variables.** Put every colour in a variable, then change them all with one class on `<html>`.

## Finding a world

1. Write the feeling before and after using the app: *cluttered, clear*; *late, on time*.
2. List five physical things that go through that change. Skip the first one, because everyone thinks of it.
3. Pick the one you can draw well with CSS, SVG or a picture the user has the right to use.
4. Take 5 to 7 colours from it and name them after what they are: `--foam`, `--sea`, `--coral`. Names like that keep the page honest.
5. Map them to the kit's variables.

## Example: colour variables

From the screenshot tool's page, where everything is from one photograph:

```css
:root {
  --foam: #e9f1ef;  --ink: #06262a;  --sea: #1b7173;  --deep: #0a3a3f;  --coral: #ff6d4d;
  --bg: var(--foam);  --main: var(--coral);  --on-main: var(--ink);
}
```

And the two moods of the menu bar cleaner's page:

```css
:root  { --bg: #ffb31a; --ink: #17130a; --main: #17130a; --on-main: #ffc34d; --wt: 860; --wd: 122%; }
.quiet { --bg: #0f1617; --ink: #eef2ee; --main: #ffb31a; --on-main: #17130a; --wt: 330; --wd: 100%; }
h1, h2 { font-weight: var(--wt); font-stretch: var(--wd); transition: font-weight .7s, font-stretch .7s; }
```
