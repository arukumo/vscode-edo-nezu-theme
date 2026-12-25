# Change Log

All notable changes to the "edo-nezu-theme" extension will be documented in this file.

Check [Keep a Changelog](http://keepachangelog.com/) for recommendations on how to structure this file.

## [1.0.0] - 2026-12-25

First stable release.

- Refined the extension icon: a more compact and playful take on mitsudomoe, a traditional Japanese pattern.
- Adjusted colors. To keep a previous color, override it with `workbench.colorCustomizations` (see "Tips & Customization" in `README.md`).

  | Theme | Target | Before | After |
  | --- | --- | --- | --- |
  | Dark | HTML/XML attribute names, so that attribute values stand out | `#d4aca1` | `#a99e93` |
  | Dark | HTML/XML attribute values | `#cfcfcc` | `#d4aca1` |
  | Dark | Selected item in an unfocused list, such as the Explorer, for better visibility (`list.inactiveSelectionBackground`) | `#221908` | `#2a1f0a` |
  | Dark | Current line highlight, for better visibility (`editor.lineHighlightBackground`) | `#1e160780` | `#2a1f0a80` |
  | Light | HTML/XML attribute names, so that attribute values stand out | `#aa2f2e` | `#6f514c` |
  | Light | HTML/XML attribute values | `#1a1306` | `#aa2f2e` |
  | Light | Keywords, HTML/XML tags, and suggest widget highlights, for a calmer look | `#004898` | `#274a78` |
  | Light | Git renamed and submodule colors | `#004898` | `#006e9d` |
  | Light | Terminal bright blue, for a calmer look | `#004898` | `#274a78` |
  | Light | Terminal green | `#007b43` | `#316745` |

- Consolidated similar colors into existing ones to reduce the palette. The visual difference is subtle, and alpha values are unchanged.

  | Theme | Target | Before | After |
  | --- | --- | --- | --- |
  | Dark | Line numbers, active indent guide, terminal selection (`editorLineNumber.foreground`, `editorIndentGuide.activeBackground1`, `terminal.selectionBackground`) | `#5a524c` | `#524e4d` |
  | Dark | Active text, selection highlights, scrollbars (`tab.activeForeground`, `input.foreground`, `dropdown.foreground`, `editor.selectionBackground`, `editor.selectionHighlightBackground`, `editor.inactiveSelectionBackground`, `editor.wordHighlightBackground`, `editor.wordHighlightStrongBackground`, `scrollbarSlider.*`, `terminal.ansiBrightWhite`) | `#f5f2eb` | `#f2eee8` |
  | Dark | Git ignored files, terminal bright black (`gitDecoration.ignoredResourceForeground`, `terminal.ansiBrightBlack`) | `#6b625b` | `#78716c` |
  | Dark | Sash hover border (`sash.hoverBorder`) | `#b8b2b2` | `#dad6d0` |
  | Dark | Terminal black (`terminal.ansiBlack`) | `#201707` | `#1e1607` |
  | Dark | Terminal bright green (`terminal.ansiBrightGreen`) | `#a2be94` | `#b5c7a3` |
  | Light | Selection and current line highlights (`editor.selectionBackground`, `editor.selectionHighlightBackground`, `editor.inactiveSelectionBackground`, `editor.lineHighlightBackground`) | `#241a08` | `#1a1306` |
  | Light | Markdown blockquote border (`textBlockQuote.border`) | `#4d5141` | `#8c877d` |

- Added a color for character entities such as `&lt;` and `&amp;` (`constant.character.entity`) to **Edo Nezu Dark & Light**, matching attribute names.
- Added Activity Bar item styling (`activityBar.activeBackground`, `modernActivityBarItem.*`) to **Edo Nezu Dark**.
- Replaced deprecated `modernActivityBar.*` color keys with `modernActivityBarItem.*` in **Edo Nezu Light**.
- Improved wording and clarity in `README.md`.
- Updated search keywords in `package.json`.

## [0.1.3] - 2026-09-03

- **Edo Nezu Material Icon Theme**:
  - Hid explorer arrows (`hidesExplorerArrows: true`) for a cleaner, minimalist tree view.

## [0.1.2] - 2026-09-02

- Refined UI and syntax colors in **Edo Nezu Dark** to reduce glare and balance the overall tone:

  | Theme | Target | Before | After |
  | --- | --- | --- | --- |
  | Dark | Keywords and syntax structure (`keyword`, `storage`, HTML/XML tags) | `#9dd4cb` | `#8fbcbb` |
  | Dark | Suggest widget highlights (`editorSuggestWidget.highlightForeground`, `editorSuggestWidget.focusHighlightForeground`) | `#9dd4cb` | `#8fbcbb` |
  | Dark | Git status (`gitDecoration.renamedResourceForeground`, `gitDecoration.submoduleResourceForeground`) | `#9dd4cb` | `#8fbcbb` |
  | Dark | Terminal ANSI colors (`terminal.ansiBlue`, `terminal.ansiCyan`, `terminal.ansiBrightBlue`, `terminal.ansiBrightCyan`) | `#9dd4cb` | `#8fbcbb` |
  | Dark | Strings, attributes, and data keys (`string`, `entity.other.attribute-name`, JSON/YAML keys) | `#d3aeb4` | `#d4aca1` |
  | Dark | Terminal ANSI Magenta (`terminal.ansiMagenta`) | `#d3aeb4` | `#d4aca1` |
  | Dark | Comments, quotes, and link base colors (`comment`, `textLink.foreground`) | `#88a37b` / `#a4c2a9` | `#9aaf9a` |
  | Dark | Markdown headings, bold text, and list bullets (`markup.heading`, `markup.bold`, list bullets) | `#88a37b` / `#a4c2a9` | `#9aaf9a` |
  | Dark | Git diff and status (`gitDecoration.addedResourceForeground`, `gitDecoration.untrackedResourceForeground`, `editorGutter.addedBackground`) | `#88a37b` / `#a4c2a9` | `#9aaf9a` |
  | Dark | Terminal ANSI Green and command execution success marker (`terminal.ansiGreen`, `terminalCommandDecoration.successBackground`) | `#88a37b` / `#a4c2a9` | `#9aaf9a` |
  | Dark | Buttons (`button.background`) | `#5d7d6b` | `#5b7454` |
  | Dark | Focus borders and inputs (`focusBorder`, `inputOption.activeBorder`, `inputOption.activeBackground`) | `#5d7d6b` | `#5b7454` |
  | Dark | Activity bar badge (`activityBarBadge.background`) | `#5d7d6b` | `#5b7454` |
  | Dark | Progress bar and remote indicator (`progressBar.background`, `statusBarItem.remoteBackground`) | `#5d7d6b` | `#5b7454` |
  | Dark | Markdown blockquote border (`textBlockQuote.border`) | `#5d7d6b` | `#5b7454` |
  | Dark | Active link, for better visibility (`textLink.activeForeground`) | `#9dd4cb` | `#b5c7a3` |

## [0.1.1] - 2026-08-29

- Adjusted colors in **Edo Nezu Light**:

  | Theme | Target | Before | After |
  | --- | --- | --- | --- |
  | Light | Input and dropdown backgrounds, to soften pure white glare (`input.background`, `dropdown.background`) | `#ffffff` | `#fffffc` |
  | Light | Primary UI accents (`button.background`, `activityBarBadge.background`, `focusBorder`, `progressBar.background`, etc.) | `#5b7454` / `#03512e` | `#5d7d6b` |
  | Light | Git untracked/added status colors | `#03512e` | `#5b7454` |
  | Light | Debugging status bar (`statusBar.debuggingBackground`) | `#d4d0c8` | `#dbced1` |
  | Light | Active link (`textLink.activeForeground`) | `#009b78` | `#5d7d6b` |

- Refined UI and syntax colors across themes:
  - **Edo Nezu Light**:
    - Added Modern Activity Bar styling (`modernActivityBar.*`).
    - Added `panel.background` (`#eeeaec`) to unify background colors across Problems, Output, Debug Console, and Terminal panels.
    - Adjusted list hover and selection colors (`list.hoverBackground`, `list.activeSelectionBackground`, `list.inactiveSelectionBackground`).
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

  | Theme | Target | Before | After |
  | --- | --- | --- | --- |
  | Dark | Terminal selection, for better visibility (`terminal.selectionBackground`) | `#39342c80` | `#5a524c80` |
  | Dark | Debugging status bar, for a softer tone (`statusBar.debuggingBackground`) | `#80503f` | `#947a6d` |
  | Dark | Markdown headings, for a calmer look | `#bbce91` | `#a4c2a9` |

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
