---
name: web-motion-source-audit
description: Run a bounded static scan over CSS files for common web-motion source patterns such as layout-property animation, broad transitions, persistent will-change, and missing reduced-motion rules. Use as an initial source review; it does not render pages or prove accessibility or performance.
---

# Web motion source audit

Use the bundled Python script to flag a small set of review prompts in authorized CSS source. Requires Python 3.9+ and uses only the standard library.

```bash
python scripts/audit_motion.py PATH [--format markdown|json]
```

## Workflow

1. Confirm the CSS directory is within the authorized project.
2. Run the script on the narrowest relevant directory. It reads only `.css` files and does not execute project code or make network requests.
3. Review each reported file and line in context. Findings are heuristic prompts, not automatic defects.
4. Check rendered desktop and mobile states, keyboard interaction, focus, touch behavior, and actual `prefers-reduced-motion` behavior in a browser.
5. Report unscanned files, exclusions, and checks that require a browser.

## Rules

- `layout-property-in-animation`: a keyframe block assigns a layout-affecting property such as `top`, `width`, or `margin`.
- `broad-transition`: `transition: all` can animate unintended properties.
- `will-change-all`: `will-change: all` is unusually broad and warrants review.
- `missing-reduced-motion-rule`: the scanned CSS file contains animation/transition declarations but no reduced-motion media query in that file. The rule may exist in another file or be implemented in script.

## Limits

This is a small pattern scanner, not a CSS parser. It may miss nested, generated, minified, or JavaScript-driven motion and may flag safe code. It does not measure frame rate, layout shifts, battery impact, visual quality, or compliance. A clean result is not proof that motion is safe or accessible.
