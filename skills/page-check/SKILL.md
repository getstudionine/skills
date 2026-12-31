---
name: page-check
description: Check a landing page or app page before it ships, then fix what's wrong. Finds broken links and files, missing share and search tags, leftover placeholders, small text, missing keyboard focus, unhandled reduced motion and FAQ data that doesn't match the page, and takes desktop and phone pictures to look at. Use when asked to review, check, polish or QA a landing page, or before publishing one.
---

# Page check

Two scripts find what a machine can find. Then you look at the page, because most of what makes a page good or bad isn't in the code.

## 1. Run the checker

```sh
python3 scripts/check_page.py path/to/page.html [--root path/to/site]
```

Paths are relative to this skill's folder. It needs only Python 3.9 or later, and doesn't go online. `--root` is the folder that `/` links point to; it defaults to the page's own folder. It ends with exit code 1 if there are errors.

- **Error**: broken for someone. Fix it.
- **Look**: may be fine. Decide, and say why if you leave it.

It reads the HTML as written. For a page drawn by a framework, build it first and check the result.

## 2. Take pictures

```sh
python3 scripts/shoot.py path/to/page.html out-folder [--height 5000]
```

This uses Chrome, Chromium, Edge or Brave without opening a window, and works with a file or a URL. You get the first screen and the long page at 1440 and 390 pixels wide. The long pictures use reduced motion, so blocks that fade in are all there. Open all four and look at them.

## 3. Look

**First screen**
- In three seconds: what is it, who is it for, what do I press?
- With the logo covered, could it be a page for another product? If so, that's the main finding.

**The whole page**
- Read only the headlines. Do they tell the story?
- Do two sections in a row have the same layout?
- Is one colour doing the pointing, or are several?
- Is any text over a picture hard to read?
- Is there a gap or a crowded spot that nobody chose?

**Phone**
- Does anything stick out sideways? Do words break badly in the headline?
- Are there demos that need a mouse, or links to parts that are hidden?

**Truth**
- Does each number, quote, logo and claim have a source? Is the price the same everywhere?

**Hands**
- Use every control with mouse and keyboard if you can control a browser. If you can't, read the code for it and say that you didn't try it.

## 4. Report and fix

List what you found, worst first, one line each: where, what, and the fix. Fix errors straight away if the user asked for a polish or a fix; if they asked for a review, stop at the list. Don't redesign the page during a check. After fixing, run both scripts again, and say what is still open.
