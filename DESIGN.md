---
name: When response matters
description: Project site of NKKP Advanced 155029, set as a mid-century research quarterly whose lead department is the matched pair.
colors:
  rc2s2-teal: "#1f8ea3"
  teal-text: "#146a7a"
  teal-tint: "#d4ebf0"
  divergence-red: "#b3261e"
  red-tint: "#f7e3e1"
  paper: "#ffffff"
  slate-ink: "#1b2b35"
  slate-ink-2: "#4a5c66"
  hairline: "#c8d3d8"
typography:
  display:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "clamp(2.4rem, 6.2vw, 4.6rem)"
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: "-0.025em"
  display-mobile:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "2.15rem"
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: "-0.025em"
  headline:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "clamp(2rem, 4.2vw, 3rem)"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.015em"
  headline-mobile:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "1.85rem"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.015em"
  dek:
    fontFamily: "Source Serif 4, Source Serif 4 fb, Georgia, serif"
    fontSize: "clamp(1.35rem, 2.4vw, 1.85rem)"
    fontWeight: 600
    lineHeight: 1.3
  dek-mobile:
    fontFamily: "Source Serif 4, Source Serif 4 fb, Georgia, serif"
    fontSize: "1.45rem"
    fontWeight: 600
    lineHeight: 1.3
  title:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "clamp(1.5rem, 2.6vw, 2.15rem)"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.012em"
  title-sm:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "1.3rem"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.005em"
  name:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "1.05rem"
    fontWeight: 700
    lineHeight: 1.3
  name-mobile:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "1.1rem"
    fontWeight: 700
    lineHeight: 1.3
  index-title:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 700
    lineHeight: 1.25
  lead:
    fontFamily: "Source Serif 4, Source Serif 4 fb, Georgia, serif"
    fontSize: "1.15rem"
    fontWeight: 400
    lineHeight: 1.6
  body:
    fontFamily: "Source Serif 4, Source Serif 4 fb, Georgia, serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.62
    fontFeature: "\"onum\", \"pnum\""
  prompt:
    fontFamily: "Courier Prime, ui-monospace, monospace"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.5
  subtitle:
    fontFamily: "Source Serif 4, Source Serif 4 fb, Georgia, serif"
    fontSize: "clamp(1rem, 1.6vw, 1.2rem)"
    fontWeight: 400
    lineHeight: 1.4
  note:
    fontFamily: "Source Serif 4, Source Serif 4 fb, Georgia, serif"
    fontSize: "0.95rem"
    fontWeight: 400
    lineHeight: 1.45
  gantt-desc:
    fontFamily: "Source Serif 4, Source Serif 4 fb, Georgia, serif"
    fontSize: "0.9rem"
    fontWeight: 400
    lineHeight: 1.35
  meta:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "0.85rem"
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: "0.04em"
  nav:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "0.8rem"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "0.09em"
  label:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "0.78rem"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "0.09em"
  meta-mobile:
    fontFamily: "Quicksand, Quicksand fb, ui-rounded, system-ui, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 600
    lineHeight: 1.5
rounded:
  none: "0px"
  focus: "1px"
  full: "50%"
spacing:
  row: "12px"
  slot: "14px"
  head-gap: "18px"
  gutter: "clamp(16px, 5vw, 80px)"
  colgap: "clamp(24px, 4vw, 56px)"
  dept: "clamp(36px, 5vw, 56px)"
  measure: "68ch"
components:
  nav-link:
    textColor: "{colors.slate-ink}"
    typography: "{typography.nav}"
    padding: "6px 0"
  nav-link-current:
    textColor: "{colors.teal-text}"
  department-head:
    textColor: "{colors.slate-ink}"
    typography: "{typography.title}"
  cue-mark:
    backgroundColor: "{colors.teal-tint}"
    textColor: "{colors.slate-ink}"
    padding: "0 0.12em"
  prompt-line:
    textColor: "{colors.slate-ink}"
    typography: "{typography.prompt}"
  divergence-note:
    textColor: "{colors.divergence-red}"
    typography: "{typography.label}"
  divergence-row-hover:
    backgroundColor: "{colors.red-tint}"
  table-head:
    textColor: "{colors.slate-ink-2}"
    typography: "{typography.label}"
  gantt-bar:
    backgroundColor: "{colors.rc2s2-teal}"
    height: "16px"
  gantt-bar-thin:
    backgroundColor: "{colors.rc2s2-teal}"
    height: "4px"
  milestone-dot:
    backgroundColor: "{colors.paper}"
    rounded: "{rounded.full}"
    size: "20px"
  masthead-o:
    backgroundColor: "{colors.rc2s2-teal}"
    rounded: "{rounded.full}"
    size: "0.6em"
---

# Design System: When response matters

## Overview

**Creative North Star: "The Research Quarterly"**

The site is set like a strict mid-century research quarterly printed on white coated stock: a heavy masthead rule, a department rule above every section, ruled lists instead of cards, and one spot colour used the way a two-colour press would use it. The lead department is the matched pair: the same question asked by two people, set in the two columns of the grid, with the coding dimensions that changed noted in the margin. Everything else (domains, team, work plan, outputs) is a further department of the same issue.

Density is that of a printed journal page: generous outer gutters, reading columns held to a measure, rows separated by hairlines rather than boxes. Hierarchy comes from rule weight, the rounded display face against the serif reading face, and position on the grid, never from fills, shadows or containers. The RC2S2 circle is the only ornament: it stands in for the "o" of the masthead, it is the favicon, and it recurs as the milestone dot on the work plan.

The system refuses the academic-project template of a hero band over a grid of cards. Model answers are always typeset as invented illustration, labelled as such in the department note.

**Key Characteristics:**
- White paper, slate ink, one teal spot, red reserved for divergence.
- Rules carry the structure: 6px masthead and footer, 4px department, 2px list head, 1px hairline rows.
- Quicksand for masthead, page titles, department heads and labels; Source Serif 4 for reading; Courier Prime only for literal prompts.
- Square corners everywhere; the circle is the one curved form.
- Flat: no fills behind content, no drop shadows.

## Colors

A two-colour print palette: slate ink on white with a single teal spot, plus a red that appears only where answers diverge.

### Primary
- **RC2S2 Teal** (rc2s2-teal): the spot ink for marks only: the masthead circle, the favicon, gantt bars, the current-page nav underline, the cue-series separators, the focus ring and the underline of cue highlights. Below 4.5:1 on paper, so never used for text.
- **Deep Teal Ink** (teal-text): the teal that text may carry: links, the current nav item, numbering of domains and questions, status and date labels.
- **Teal Wash** (teal-tint): the highlight under the asker's cue sentence and the text-selection colour.

### Secondary
- **Divergence Red** (divergence-red): only for divergence in the matched pair: the rule above a differing segment and its margin note.
- **Divergence Wash** (red-tint): the hover fill of a differing segment row.

### Neutral
- **Coated Paper** (paper): the page ground; also the fill of milestone dots.
- **Slate Ink** (slate-ink): all primary text and every heavy rule (masthead, department, footer, list heads, milestone outlines, year ticks).
- **Slate Grey** (slate-ink-2): secondary text at 7:1: subtitles, department notes, table heads, roles, identical segments, the footer body.
- **Hairline** (hairline): 1px row dividers, gantt month grid, the language separator.

### Named Rules
**The Spot Ink Rule.** RC2S2 Teal marks; it never sets type. Any teal text uses Deep Teal Ink.

**The Red Means Divergence Rule.** Divergence Red appears only where the two answers differ. It is not an error, warning or emphasis colour anywhere else.

## Typography

**Display Font:** Quicksand (with the metric-matched "Quicksand fb", then ui-rounded, system-ui), self-hosted, variable 300–700
**Body Font:** Source Serif 4 (with the metric-matched "Source Serif 4 fb", then Georgia), self-hosted, roman and italic; Hungarian pages also preload the latin-ext subsets
**Label/Mono Font:** Courier Prime (with ui-monospace), self-hosted, 400 only

**Character:** a soft, round geometric display face set heavy and tight against a sober book serif with old-style figures; the typewriter appears only where the page quotes what a user typed to a model.

### Hierarchy
- **Display** (700, clamp(2.4rem, 6.2vw, 4.6rem), 0.95): the masthead title only, with the teal circle as its "o". Display-mobile (2.15rem) at ≤900px.
- **Headline** (700, clamp(2rem, 4.2vw, 3rem), 1.1): the page title (h1) of every section page. Headline-mobile (1.85rem) at ≤900px.
- **Dek** (Source Serif 4 600, clamp(1.35rem, 2.4vw, 1.85rem), 1.3): the home page's one-sentence thesis, which is its h1; balanced, max 34em. Dek-mobile (1.45rem) at ≤900px.
- **Title** (700, clamp(1.5rem, 2.6vw, 2.15rem), 1.15): department heads (h2), at display scale beside an italic department note.
- **Title-sm** (700, 1.3rem, 1.25): h3 inside departments; index-title (1rem) in the compact domain index.
- **Name** (700, 1.05rem, 1.3): the first column of the team table; name-mobile (1.1rem) when rows stack at ≤600px.
- **Lead** (Source Serif 4 400, 1.15rem, 1.6): section-page intro paragraphs and domain descriptions, at the reading measure.
- **Body** (400, 1.0625rem, 1.62): all reading text, old-style proportional figures, held to a 68ch measure where the column is free. Line-height drops to 1.55 for body and domain text at ≤600px.
- **Prompt** (Courier Prime 400, 1rem, 1.5): the literal text an asker sends a model.
- **Subtitle** (Source Serif 4 italic, clamp(1rem, 1.6vw, 1.2rem), 1.4): the masthead subtitle; 0.95rem at ≤900px.
- **Note** (Source Serif 4, 0.95rem, 1.4–1.5): the serif note step: italic department notes, the pair's footnote, the work plan's "now" line, plus roman domain-index blurbs, the status line and the footer. Gantt descriptions sit a step below (0.9rem, 1.35).
- **Meta** (Quicksand 600–700, 0.85rem): metadata: the issue box, CRQ/DRQ identifiers, segment A/B labels, Gantt WP labels, slot dates, news dates, milestone ids, pair margin notes, the language switcher. Meta-mobile (0.75rem) for the issue box at ≤900px.
- **Nav** (Quicksand 600, 0.8rem, 0.09em, uppercase): the main navigation.
- **Label** (Quicksand 700, 0.78rem, 0.06–0.09em, uppercase): every uppercase label: table and column heads, footer section labels, the domain-index head, the divergence dimension name, run-in "Status", the cue series, year ticks, domain numerals.

The display and reading faces fall back to metric-matched local faces ("Quicksand fb" on Arial at 103.9%, "Source Serif 4 fb" on Georgia at 107.5%) so swapping in the webfont does not reflow. Paragraphs, list items and cells wrap with `pretty`; headings, the subtitle and notes wrap with `balance`. On Hungarian pages at ≤600px reading text hyphenates automatically, and the generator binds articles (a, az) and "hónap" with no-break spaces; a no-wrap utility keeps compounds such as "X–MI" together.

### Named Rules
**The Typewriter Is Testimony Rule.** Courier Prime sets only literal model input (the asker prompts). Never headings, code-ish labels, dates or decoration.

**The Tabular Figures Rule.** Running text uses old-style proportional figures; tables, the work plan and news dates switch to tabular lining figures.

## Layout

A single full-width page between fluid gutters (clamp(16px, 5vw, 80px)), with grid columns separated by a fluid column gap (clamp(24px, 4vw, 56px)). The masthead row places the title left and the issue block right on a shared baseline over the 6px rule; the nav follows as one wrapped line with the language switcher pushed to the far right.

The home opening is a 1.55fr : 1fr grid: thesis and status line left, the compact ruled domain index right, then the matched pair spanning both. The pair is three columns: asker A, asker B, and a narrow margin (minmax(150px, 0.42fr)) for "What changed". The identical-in-both row spans both answer columns but its text stops at 72ch (padding, so the rule still runs full width); the pair foot, footer paragraphs and news text cap at 68ch. The team table uses a fixed layout of 22 / 28 / 50%. Body departments use an even two-column grid. Research question lists (home CRQs, domain DRQs) run in two columns; output slots run in a three-column grid. A domain department is its text at the reading measure, then a "Research questions" h3, then the two-column question list. Section pages open with the page title and an intro paragraph at the measure, 14px below.

Every department starts with clamp(36px, 5vw, 56px) of space, a 4px rule and 10px to its head; rows inside are 12–14px top and bottom over a hairline. The footer sits clamp(56px, 7vw, 96px) below under a 6px rule.

At ≤900px every grid collapses to one column and the type steps to its mobile sizes; the pair restacks into per-segment blocks with inline A/B labels, the dimension note first, and the asker prompts move into a ruled list above. At ≤600px team rows stack: name, italic position, then role.

## Elevation & Depth

Flat. Nothing is lifted; depth is conveyed by rule weight (6 / 4 / 2 / 1px) and by the tone step between slate ink and slate grey. The one box-shadow in the system is an inset 2px teal underline under a cue highlight, a printed underscore rather than elevation.

### Named Rules
**The Rule-Weight Rule.** Structure is drawn with rules, not containers: 6px opens and closes the issue, 4px opens a department, 2px heads a list or slot, 1px separates rows. No borders on all four sides, no background panels.

## Shapes

Square corners throughout: rules, bars, tables and highlights are cut flat. The only curved form is the full circle: the masthead "o", the favicon, and the work-plan milestone (paper fill, 3px slate outline). Focus rings take a 1px radius only to soften the outline.

## Components

### Navigation
- **Style:** five uppercase Quicksand items with a 28px gap, slate ink, no fills.
- **Hover:** 2px hairline underline. **Current:** Deep Teal Ink with a 2px RC2S2 Teal underline.
- **Language switcher:** "English | Magyar" in sentence case; the current language gets a 2px slate underline, the separator is hairline.

### Department
- **Head:** 4px slate rule, then the title at display scale with an optional italic slate-grey note on the same baseline, wrapping beneath on narrow screens.
- **Body:** two-column grid or a single 68ch column. On the domains page: domain text (1.15rem/1.6) at the measure, an h3 "Research questions" 1.4em below, then the two-column question list.

### Matched Pair (signature)
- **Askers:** bold Quicksand letter (A / B) above the prompt in Courier Prime; the differing cue sentence carries the teal wash with the inset teal underline.
- **Segments:** each answer segment is a grid row over a hairline. Identical text spans both answer columns in slate grey with "Identical in both" in the margin. A differing segment's rule turns Divergence Red; its margin note names the dimension in red uppercase label type with a plain-language gloss beneath; "nothing" is italic slate grey.
- **Motion:** on scroll into view, the red margin notes wipe in left to right (clip-path, 0.9s, cubic-bezier(.16,1,.3,1)); hover fills a differing row with the red wash (0.25s). Both only under no-preference for reduced motion.
- **Foot:** 1px slate rule, italic note.

### Ruled Index
- **Style:** list items under a 1px slate rule (2px above the first in the compact version), teal-text numeral, h3, slate-grey description. Hover underlines the h3 at 2px.

### Question List
- **Style:** hairline rows with the identifier (CRQ1, DRQ1.1) set run-in at the left in teal-text Quicksand, the question hanging at 4.2rem. Two columns on desktop, one at ≤900px.

### Cue Series
- **Style:** a wrapping run-in series of uppercase Quicksand terms (label step, 0.08em) separated by teal middle dots. No pills, no chip fills or borders.

### Tables (team, milestones)
- **Style:** full width, collapsed, hairline rows, label-type column heads with no rule, first column in bold Quicksand. Team positions in slate grey.

### Work Plan Gantt
- **Style:** WP name in bold Quicksand with its description in serif beneath; a 48-month hairline grid; 16px teal bars for work packages, 4px thin teal bars for continuous strands; circle milestones; year ticks as 1px slate left rules.

### Output Slots and News
- **Slots:** a three-column grid (one column at ≤900px), each slot headed by a 2px slate rule, a teal-text "when" line, an italic slate-grey empty state ("Nothing released yet.").
- **News:** 9rem date column in tabular Quicksand, text beside; stacks at ≤900px.

### Links
- **Style:** Deep Teal Ink, 1px underline at 0.2em offset; 2px on hover. Focus: 2px RC2S2 Teal outline, 3px offset, on every focusable element.

## Do's and Don'ts

### Do:
- **Do** start every department with the 4px slate rule and a Quicksand title; separate rows with 1px hairlines.
- **Do** keep teal text at Deep Teal Ink (6:1) and reserve RC2S2 Teal for marks, bars, dots and rings.
- **Do** set literal model prompts in Courier Prime (1rem/1.5) with the cue sentence washed in teal and underlined.
- **Do** take sizes from the ramp: label 0.78rem for uppercase labels, meta 0.85rem for Quicksand metadata, note 0.95rem for serif notes.
- **Do** label every model answer as invented illustration in the department note.
- **Do** collapse to one column at ≤900px and keep the matched pair readable as stacked segments with A/B labels.
- **Do** switch to tabular lining figures in tables, the gantt and dates.

### Don't:
- **Don't** use Divergence Red for anything other than a difference between the two answers.
- **Don't** put content in cards, panels or filled boxes, and don't add drop shadows.
- **Don't** use Courier Prime outside literal prompts.
- **Don't** add a second ornament beside the RC2S2 circle, and don't round rectangular elements.
- **Don't** place small uppercase kickers above headings; labels sit in table heads, footer sections and margin notes.
- **Don't** set cue terms as pills or chips; they run in a dotted series.
- **Don't** use inline styles for layout; the Gantt bar positions (left/width) are the only inline values, because they are data.
