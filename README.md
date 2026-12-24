# Edo Nezu Themes

Chic, soothing, and eye-friendly color and icon themes for Visual Studio Code, based on traditional Japanese colors.  
Designed with a well-balanced palette for readability and reduced glare to keep typing comfortable during long sessions.

---

🌸 Japanese note  
日本の伝統色を使用して作成したカラーテーマです。目に優しく、長時間作業していても疲れにくい配色を目指しています。

---

## Concept

- **Easy on the eyes**: Tones down harsh blue and high-glare hues.
- **Traditional Japanese colors**: Thoughtfully selected muted, grayish tones from Edo-nezu and other traditional Japanese palettes.
- **Reduced brightness**: Avoids primary colors as well as pure white and black (`#FFFFFF`/`#000000`) to prevent harsh glare.
- **Minimal palette**: Uses a small, carefully chosen set of colors to keep your code from looking busy.
- **Functional contrast**: Preserves clear syntax hierarchy and practical readability.
- **Balanced visual depth**: Balances advancing and receding colors so keywords and syntax guide the eye without jumping out aggressively.
- **Everyday comfort**: Designed for daily work, like comfortable casual wear rather than flashy luxury wear.

## Themes Included

Color palettes and contrast balances are continually refined through daily coding use.

### Color Themes

- **Edo Nezu Dark**: designed for coders
- **Edo Nezu Light**: designed for writers

> 💡 Preview themes in your browser at [VS Code Themes > Edo Nezu Theme](https://vscodethemes.com/e/arukumo.edo-nezu-theme/edo-nezu-light).

### File Icon Themes

- **Edo Nezu Icon Theme**: ideal for dark themes
- **Edo Nezu Material Icon Theme**: ideal for light themes

## Screenshots

### Edo Nezu Dark & edo-nezu-icon-theme

_Inspired by chalkboards and chalk. An eye-friendly dark theme with reduced blue tones._

![Edo Nezu Dark](images/edo-nezu-dark.png)

### Edo Nezu Dark & edo-nezu-material-icon-theme

_Dark folder tones bring a calm, tranquil feel._

![Edo Nezu Dark](images/edo-nezu-dark2.png)

### Edo Nezu Light & edo-nezu-material-icon-theme

_Inspired by Japanese washi paper and sumi ink. A low-glare, highly readable light theme._

![Edo Nezu Light](images/edo-nezu-light.png)

### Edo Nezu Light & edo-nezu-icon-theme

_Yellow folders add a touch of brightness._

![Edo Nezu Light](images/edo-nezu-light2.png)

## Installation & Usage

### 1. Install Extension

Search for **Edo Nezu Theme** in the VS Code Extensions view (`Ctrl+Shift+X` / `Cmd+Shift+X`) and click **Install**.  
Or install from [Marketplace > Edo Nezu Theme](https://marketplace.visualstudio.com/items?itemName=arukumo.edo-nezu-theme).

### 2. Activate Themes

- **Color Theme**: Press `Ctrl+K Ctrl+T` (or `Cmd+K Cmd+T`) and select **Edo Nezu Dark** or **Edo Nezu Light**.
- **File Icon Theme**: Open the Command Palette (`Ctrl+Shift+P` / `Cmd+Shift+P` or `F1`), run **Preferences: File Icon Theme**, and select **Edo Nezu Icon Theme** or **Edo Nezu Material Icon Theme**.

Or configure manually in your user `settings.json` (or `.vscode/settings.json` in your workspace):

```json
// Edo Nezu Dark & edo-nezu-icon-theme
{
  "workbench.colorTheme": "Edo Nezu Dark",
  "workbench.iconTheme": "edo-nezu-icon-theme"
}

// Edo Nezu Light & edo-nezu-material-icon-theme
{
  "workbench.colorTheme": "Edo Nezu Light",
  "workbench.iconTheme": "edo-nezu-material-icon-theme"
}
```

## Tips & Customization

### 1. Display Color Settings

This theme uses delicate, in-between tones, so it may look different on some monitors. If needed, try adjusting your monitor's color profile or RGB settings.  
(For example, my laptop and external monitor were from the same manufacturer but showed different colors, so I adjusted the monitor's RGB settings.)

### 2. VS Code Color Settings

If you prefer the colors from an older version, check [CHANGELOG.md](CHANGELOG.md) for past color codes and keys.  
See: [VS Code docs > Theme Color](https://code.visualstudio.com/api/references/theme-color)

```json
"workbench.colorCustomizations": {
  "[Edo Nezu Light]": {
    // Override or restore specific UI colors
    "editor.background": "#fbf8f5",
    "statusBar.background": "#f7f5f2"
  }
}
```

## What is "Edo-Nezu"?

"Edo-nezu" (江戸鼠, literally "Edo mouse-gray") is a traditional Japanese color characterized by warm brown or gray tones.

During the Edo period (1603–1868), the Tokugawa shogunate repeatedly issued strict sumptuary laws prohibiting commoners from wearing vivid, opulent colors such as deep red and purple. Restricted to using only subdued tones like brown and gray, the townspeople of Edo exercised great ingenuity, creating hundreds of delicate and subtle shades. This aesthetic sensibility became known as "Shijūhatcha Hyaku-nezu" (四十八茶百鼠, meaning a vast variety of brown and gray colors), symbolizing the rich variety and nuance found within these colors.

Edo-nezu became popular as a symbol of "_iki_" (粋) — a refined, understated style born from the ability to elevate strict constraints into a creative aesthetic.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for detailed release notes and version history.

## License

This project is licensed under the [MIT License](LICENSE).
Copyright (c) 2026 arukumo.

### Credits & Acknowledgments

- Icon assets are adapted from:
  - [Gruvbox Icon Theme](https://github.com/azat-io/vscode-gruvbox-icon-theme) by azat-io (MIT License)
  - [Gruvbox Material Icon Theme](https://github.com/Jonathan-Harty/vscode-material-icon-theme) by Jonathan Harty (MIT License)
  - [Material Icon Theme](https://github.com/PKief/vscode-material-icon-theme) by Philipp Kief (MIT License)

---

## Support

If you enjoy these themes, you can support my work by buying me a coffee.

<a href="https://www.buymeacoffee.com/arukumo"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me a Coffee" width="150"></a>
