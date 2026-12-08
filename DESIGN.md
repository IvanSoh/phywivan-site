---
name: phywivan Physics Metro
description: Night-transit wayfinding for a free physics lab. Exam boards are lines, syllabus sections are stations.
colors:
  bg-dark: "#0a0f1c"
  surface-dark: "#111a2e"
  panel-dark: "#0e1526"
  ink-dark: "#e8edf7"
  muted-dark: "#93a0b8"
  line-dark: "#223050"
  bg-light: "#f5f7fa"
  surface-light: "#ffffff"
  panel-light: "#eef1f6"
  ink-light: "#0a1222"
  muted-light: "#4d5a70"
  line-light: "#d6dce6"
  system-dark: "#7aa7ff"
  system-light: "#1f4fd1"
  line-0625: "#ffb020"
  line-0625-deep: "#d98300"
  line-4ph1: "#ff4fa3"
  line-4ph1-deep: "#d6247a"
  line-9702: "#22d3e6"
  line-9702-deep: "#0a9fb0"
  board: "#060a14"
  led: "#ffb020"
  open-dark: "#45d98e"
  open-light: "#11804a"
typography:
  display:
    fontFamily: "Saira, system-ui, sans-serif"
    fontSize: "clamp(34px, 5.2vw, 60px)"
    fontWeight: 600
    lineHeight: 1.02
    letterSpacing: "-0.015em"
  heading:
    fontFamily: "Saira, system-ui, sans-serif"
    fontSize: "clamp(22px, 2.6vw, 28px)"
    fontWeight: 600
    lineHeight: 1.15
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Noto Sans, Noto Sans SC, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.6
  board:
    fontFamily: "Doto, Saira, monospace"
    fontSize: "17px"
    fontWeight: 700
    letterSpacing: "0.04em"
rounded:
  sm: "8px"
  md: "10px"
  lg: "12px"
  xl: "16px"
  pill: "999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  section: "clamp(32px, 5vw, 64px)"
components:
  line-pill:
    backgroundColor: "{colors.line-0625}"
    textColor: "{colors.bg-dark}"
    rounded: "{rounded.pill}"
    height: "44px"
  line-pill-big:
    rounded: "{rounded.pill}"
    height: "60px"
  button-primary:
    backgroundColor: "{colors.system-dark}"
    textColor: "{colors.bg-dark}"
    rounded: "{rounded.md}"
    height: "44px"
  departure-board:
    backgroundColor: "{colors.board}"
    textColor: "{colors.ink-dark}"
    rounded: "{rounded.lg}"
---

# phywivan: Physics Metro

## Overview
The site is a metro network. Each exam board is a line with its own colour (IGCSE 0625 amber, Edexcel 4PH1 magenta, A-Level 9702 cyan). Each syllabus section is a station; a station with a live lab is "open". Wayfinding is the navigation: "Choose your line" is the primary action on the home page, the Lines menu replaces a generic syllabus menu, syllabus pages are drawn as a route with station stops, and topic pages carry their station pills. Dark is the default (students revise on phones at night); light mode is the daytime platform.

## Colors
- Line colours own their regions: pill fills, route strokes, station rings, chapter badges. Pills always use the bright fill (`line-*`) with dark text in both modes; strokes in light mode use the `-deep` shade so they read on white.
- System blue (`system-*`) is the network's own colour for links, focus rings and primary actions (Learn with Ivan, Open the lab). It is never used for a line.
- Open green marks open stations and OPEN on the board, nothing else.
- The board and the platform screen are always `board` dark, in both modes, like real signage.

## Typography
- Saira for signage: headings, line pills, tabs, labels on the map.
- Doto dot-matrix only for board data: station codes, OPEN/SOON, NOW SHOWING, the map caption. Never for reading text.
- System stack for reading text, at 16px with 1.6 line height.

## Layout
- 1200px max content width, `max(4vw, 16px)` side padding, sections separated by a 1px rule and `section` spacing.
- Home: hero (copy and line buttons left, platform screen right) → network map → departures board beside a short intro → topic search → Learn with Ivan → free notes → guides.
- The network map keeps a 880px minimum width and scrolls sideways on phones, with a "Swipe the map" hint.

## Elevation & Depth
Flat. The only shadows are the platform screen (`0 30px 60px -30px`) and the Lines dropdown (`0 12px 32px -12px`), both offset and soft. No glows or halos.

## Shapes
Pills (999px) for lines, tabs and station chips; 10px buttons and inputs; 12px cards, questions and the board; 16px the platform screen. Stations are ringed circles; open stations are solid with the line-coloured ring. Interchanges are vertical capsules.

## Components
- Line pill `.lp` (+ `.sm`, `.big`) with a dark code capsule; set the line with `.l-0625`, `.l-4ph1`, `.l-9702`.
- Station dot `.stn` (+ `.open`).
- LED text `.led`.
- NetworkMap (`src/components/NetworkMap.astro`): three lines, chapter stations, two interchanges (Radioactivity, Space), trains running each line, a live caption on hover or focus. A station with one live lab links straight to it.
- DepartureBoard (`src/components/DepartureBoard.astro`): every lab, open first; rows flip in once.
- Platform screen (home hero): NOW SHOWING strip, the rotating sim, an Open the lab action.
- Header: line-mark logo, Lines dropdown, Past papers, Free notes, Guides, Learn with Ivan, theme toggle; a full-height Menu panel on phones.
- Footer: three coloured rails across the top.

## Do's and Don'ts
- Do give every new syllabus page, topic and lab its line colour and station number.
- Do keep the map and board generated from content, never hand-edited.
- Don't put a line colour on anything that is not that line.
- Don't use Doto for sentences, or glows and gradients for emphasis.
- Don't add a side stripe to a box; use a full border or tint (see `.trap`).
- Don't invent numbers on the board or map: counts come from the topic files.
