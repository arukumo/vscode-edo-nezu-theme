# Change Log

All notable changes to the "edo-nezu-theme" extension will be documented in this file.

Check [Keep a Changelog](http://keepachangelog.com/) for recommendations on how to structure this file.

## [1.0.0] - 2026-12-25

First stable release.

- Redesigned the extension icon.
- Refined HTML/XML syntax colors so that attribute values stand out from attribute names:
  - **Edo Nezu Dark**:
    - Adjusted attribute names from `#d4aca1` to `#a99e93`.
    - Adjusted attribute values from `#cfcfcc` to `#d4aca1`.
  - **Edo Nezu Light**:
    - Adjusted attribute names from `#aa2f2e` to `#6f514c`.
    - Adjusted attribute values from `#1a1306` to `#aa2f2e`.
  - **Edo Nezu Dark & Light**:
    - Added a color for character entities such as `&lt;` and `&amp;` (`constant.character.entity`), matching attribute names.
- Adjusted keywords, HTML/XML tags, and suggest widget highlights from `#004898` to `#274a78` in **Edo Nezu Light** for a calmer look.
- Adjusted Git renamed and submodule colors and terminal bright blue from `#004898` to `#006e9d` in **Edo Nezu Light**.
- Adjusted terminal green from `#007b43` to `#316745` in **Edo Nezu Light**.
- Added Activity Bar item styling (`activityBar.activeBackground`, `modernActivityBarItem.*`) to **Edo Nezu Dark**.
- Replaced deprecated `modernActivityBar.*` color keys with `modernActivityBarItem.*` in **Edo Nezu Light**.
- Improved wording and clarity in `README.md`.
- Updated search keywords in `package.json`.

## [0.1.3] - 2026-09-03

- **Edo Nezu Material Icon Theme**:
  - Hid explorer arrows (`hidesExplorerArrows: true`) for a cleaner, minimalist tree view.

## [0.1.2] - 2026-09-02

- Refined UI and syntax colors across themes:
  - **Edo Nezu Dark**:
    - Adjusted Blue/Cyan tones from `#9dd4cb` to `#8fbcbb` to reduce glare:
      - Keywords and syntax structure (`keyword`, `storage`, HTML/XML tags)
      - Suggest widget highlights (`editorSuggestWidget.highlightForeground`, `editorSuggestWidget.focusHighlightForeground`)
      - Git status (`gitDecoration.renamedResourceForeground`, `gitDecoration.submoduleResourceForeground`)
      - Terminal ANSI colors (`terminal.ansiBlue`, `terminal.ansiCyan`, `terminal.ansiBrightBlue`, `terminal.ansiBrightCyan`)
    - Adjusted Magenta/Pink tones from `#d3aeb4` to `#d4aca1` to reduce glare:
      - Strings, attributes, and data keys (`string`, `entity.other.attribute-name`, JSON/YAML keys)
      - Terminal ANSI Magenta (`terminal.ansiMagenta`)
    - Consolidated Green tones from `#88a37b` and `#a4c2a9` to `#9aaf9a` to balance overall color tones with updated Blue/Cyan and Magenta/Pink:
      - Comments, quotes, and link base colors (`comment`, `textLink.foreground`)
      - Markdown headings, bold text, and list bullets (`markup.heading`, `markup.bold`, list bullets)
      - Git diff and status (`gitDecoration.addedResourceForeground`, `gitDecoration.untrackedResourceForeground`, `editorGutter.addedBackground`)
      - Terminal ANSI Green and command execution success marker (`terminal.ansiGreen`, `terminalCommandDecoration.successBackground`)
    - Consolidated primary UI accents from `#5d7d6b` to `#5b7454` for a calmer, grounded look:
      - Buttons (`button.background`)
      - Focus borders and inputs (`focusBorder`, `inputOption.activeBorder`, `inputOption.activeBackground`)
      - Activity bar badge (`activityBarBadge.background`)
      - Progress bar and remote indicator (`progressBar.background`, `statusBarItem.remoteBackground`)
      - Markdown blockquote border (`textBlockQuote.border`)
    - Adjusted `textLink.activeForeground` from `#9dd4cb` to `#b5c7a3` for better visibility.

## [0.1.1] - 2026-08-29

- Refined UI and syntax colors across themes:
  - **Edo Nezu Light**:
    - Added Modern Activity Bar styling (`modernActivityBar.*`).
    - Added `panel.background` (`#eeeaec`) to unify background colors across Problems, Output, Debug Console, and Terminal panels.
    - Adjusted `input.background` and `dropdown.background` from `#ffffff` to `#fffffc` to soften pure white glare.
    - Adjusted list hover and selection colors (`list.hoverBackground`, `list.activeSelectionBackground`, `list.inactiveSelectionBackground`).
    - Adjusted primary UI accents (`button.background`, `activityBarBadge.background`, `focusBorder`, `progressBar.background`, etc.) from `#5b7454` / `#03512e` to `#5d7d6b`.
    - Adjusted Git untracked/added status colors from `#03512e` to `#5b7454`.
    - Adjusted `statusBar.debuggingBackground` from `#d4d0c8` to `#dbced1`.
    - Adjusted `textLink.activeForeground` from `#009b78` to `#5d7d6b`.
    - Refined terminal ANSI colors and command decoration highlights.
  - **Edo Nezu Dark**:
    - Added `panel.background` (`#150e04`) to unify background colors across Problems, Output, Debug Console, and Terminal panels.
  - **Edo Nezu Dark & Light**:
    - Removed `terminal.background` in favor of `panel.background`.
    - Removed `terminalOverviewRuler.*` configurations to fallback to default behavior.
- Updated `README.md` with a new Tips & Customization section for how to adjust colors.

## [0.1.0] - 2026-08-28

- Added **Edo Nezu Light** theme, a light variant based on `Edo Nezu Dark` with adjusted color tones.
- Added `color and icon` and `dark and light` search keywords in `package.json`.

## [0.0.5] - 2026-08-27

- Enhanced Introduction and Concept sections in `README.md`.
- Updated search keywords and metadata in `package.json`.
- Refined theme colors and UI visibility:
  - Adjusted `terminal.selectionBackground` from `#39342c80` to `#5a524c80` for better visibility.
  - Adjusted `statusBar.debuggingBackground` from `#80503f` to `#947a6d` for a softer tone.
  - Adjusted Markdown heading colors from `#bbce91` to `#a4c2a9` for a calmer look.
  - Added `progressBar.background` (`#5b7454`) to unify UI accents.
  - Removed `button.hoverBackground` to use the default hover effect.

## [0.0.4] - 2026-08-25

- Added **Edo Nezu Icon Theme** and **Edo Nezu Material Icon Theme**.
- Refined syntax coloring for JSON, YAML, HTML, and XML.
- Added custom styling for Markdown blockquote borders.
- Updated README and licensing documentation.

## [0.0.3] - 2026-08-24

- Adjusted Markdown heading, bold text, and list bullet colors from red tones to green tones.

## [0.0.2] - 2026-08-23

- Unify terminology to "Edo-Nezu" across README for consistency (both "Edo-nezumi" and "Edo-nezu" are historically valid).

## [0.0.1] - 2026-08-23

- Initial release with Dark Theme.
