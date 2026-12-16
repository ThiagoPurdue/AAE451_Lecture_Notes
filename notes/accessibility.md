---
title: Accessibility
---

These notes are designed to meet Web Content Accessibility Guidelines (WCAG) 2.1 Level AA, the accessibility standard adopted under Title II of the Americans with Disabilities Act for public university web content.

## What the site does

- Every figure includes descriptive alt text and a visible caption that convey all labels and key takeaways shown inside the graphic.
- Tables use semantic HTML with header rows, clear text column headers, and descriptive captions.
- Color is never the sole means of conveying information. Diagrams label every block in text and outline filled shapes; plots distinguish curves by line style and direct text labels.
- Equations render as MathML for screen-reader compatibility, with exponents, degree symbols, and word subscripts marked up to read naturally.
- Body text maintains at least a 4.5:1 contrast ratio against its background, and informative figure lines and markers maintain at least 3:1 contrast against white.
- Pages use sequential heading levels so screen-reader users can navigate reliably by section.
- The opening animation on the About page has no sound and does not start by itself. Its player has play and pause controls that work with the keyboard, and the caption under it describes everything it shows.
- Both pages and quizzes support full keyboard navigation. Inside quizzes, arrow keys select answers and Enter submits them; feedback and explanations announce in a live region, and score-screen links jump directly to the relevant review sections.
- The layout honors system light and dark mode preferences, scales up to 400% zoom, and reflows cleanly down to 320 px viewport width without horizontal page scrolling (wide tables and long equations scroll inside their own containers, and figures scale to full width on small screens).

## How the site is checked

- Prior to publication, every page is tested with the axe accessibility engine against WCAG 2.1 A and AA rules in both light and dark modes at desktop width and 320 px width (including horizontal overflow checks). Every quiz is audited inside its page across four states: unanswered question, incorrect response with explanation, correct response with explanation, and final score screen. The player of the opening animation is checked inside its page too.
- Manual review verifies every figure's alt text alongside the rendered graphic and inspects screenshots across desktop and 320 px widths in light and dark modes.

## Known limitations

- Figures are fixed-aspect graphics, so embedded text labels appear smaller than body text on narrow mobile screens even at full width; readers can zoom in or rely on the alt text and caption.
- Figures retain a white background in dark mode.
- The site has not yet been tested directly with assistive-technology users; current verification relies on automated axe audits and semantic markup checks.
- External links lead to third-party documents and websites outside this site's control.

## Report a barrier

If any page or widget is difficult to use with your browser, screen reader, or assistive technology, please contact the instructor, Prof. Thiago Guimarães, School of Aeronautics and Astronautics, Purdue University (email listed in the [Purdue directory](https://www.purdue.edu/directory/)), or message through Brightspace. Include the page title and a brief description of the issue so an accessible alternative can be provided. Purdue students may also request accommodations through the Purdue Disability Resource Center.
