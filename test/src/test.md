---
title: Edo Nezu Markdown Test
description: フロントマター（YAML）の確認用
tags: [theme, markdown, test]
draft: false
version: 1.0.0
---

<!-- Markdown: 見出し、強調、リスト、引用、リンク、画像、コード、表、HTML、数式、図、脚注などの確認用（中身はダミー） -->

# 見出し 1: Lorem ipsum dolor sit amet

## 見出し 2: Consectetur adipiscing elit

### 見出し 3: Sed do eiusmod tempor

#### 見出し 4: Incididunt ut labore

##### 見出し 5: Et dolore magna aliqua

###### 見出し 6: Ut enim ad minim veniam

Setext 見出し 1
===============

Setext 見出し 2
---------------

## 強調

本文の段落です。Lorem ipsum dolor sit amet, consectetur adipiscing elit. 吾輩は猫である。名前はまだ無い。

- **太字（アスタリスク）** と __太字（アンダースコア）__
- *斜体（アスタリスク）* と _斜体（アンダースコア）_
- ***太字の斜体*** と ___太字の斜体___
- **太字の中に *斜体* を入れる** / *斜体の中に **太字** を入れる*
- ~~取り消し線~~ と ~~**太字の取り消し線**~~
- `インラインコード` と **`太字のコード`**
- <ins>下線（HTML）</ins>、<mark>マーカー（HTML）</mark>、H<sub>2</sub>O、x<sup>2</sup>

行末にスペース 2 つで改行します。  
この行は改行された次の行です。<br>
HTML の br タグでも改行します。

## リスト

- 箇条書き レベル 1
  - 箇条書き レベル 2
    - 箇条書き レベル 3
      - 箇条書き レベル 4
- 箇条書きの中の段落

  続きの段落です。Duis aute irure dolor in reprehenderit.

* アスタリスクの箇条書き
* もう一つ

+ プラスの箇条書き
+ もう一つ

1. 番号付き 1
2. 番号付き 2
   1. 入れ子の番号付き 2-1
   2. 入れ子の番号付き 2-2
      - 番号付きの中の箇条書き
3. 番号付き 3

7. 7 から始まる番号付き
8. 次の番号

- [x] 完了したタスク
- [ ] 未完了のタスク
  - [x] 入れ子の完了タスク
  - [ ] 入れ子の未完了タスク

## 引用

> 引用のボーダー（`textBlockQuote.border`）と背景（`textBlockQuote.background`）の確認用です。
> Excepteur sint occaecat cupidatat non proident.
>
> > 入れ子の引用 レベル 2
> >
> > > 入れ子の引用 レベル 3
>
> ### 引用の中の見出し
>
> - 引用の中の箇条書き
> - **引用の中の太字** と *斜体* と `コード`
>
> ```js
> // 引用の中のコードブロック
> const quote = true;
> ```

> [!NOTE]
> GitHub 形式のアラート（NOTE）です。

> [!TIP]
> GitHub 形式のアラート（TIP）です。

> [!IMPORTANT]
> GitHub 形式のアラート（IMPORTANT）です。

> [!WARNING]
> GitHub 形式のアラート（WARNING）です。

> [!CAUTION]
> GitHub 形式のアラート（CAUTION）です。

## リンク

- インラインリンク: [Example](https://example.com)
- タイトル付きリンク: [Example](https://example.com "リンクのタイトル")
- 参照リンク: [参照リンク][ref1]、[大文字小文字を区別しない参照][REF1]
- 省略形の参照リンク: [example.org][]
- 自動リンク: <https://example.com/auto> と <mail@example.com>
- 素の URL: https://example.com/bare
- ページ内リンク: [表へ移動](#表)
- 相対パスのリンク: [README](../README.md)
- HTML のリンク: <a href="https://example.com">a タグ</a>

[ref1]: https://example.com/ref1 "参照リンクのタイトル"
[example.org]: https://example.org

## 画像

![ダミー画像](../assets/test.png "画像のタイトル")

![SVG 画像][logo]

[![リンク付き画像](../assets/test.svg)](https://example.com)

<img src="../assets/test.png" alt="HTML の img タグ" width="64">

[logo]: ../assets/test.svg "参照形式の画像"

## コード

インラインコード: `const color = "#1a1306";`、バッククォートを含むコード: `` `code` ``

```js
// JavaScript
import { readFile } from "node:fs/promises";

const palette = {
  background: "#1a1306", // 憲法黒茶
  accent: "#5b7454",     // 苔色
  count: 42,
  enabled: true,
};

export async function load(path = "./palette.json") {
  const text = await readFile(path, "utf8");
  return JSON.parse(text) ?? palette;
}
```

```ts
// TypeScript
interface Color {
  name: string;
  hex: `#${string}`;
  alpha?: number;
}

type Theme = "dark" | "light";

class Palette<T extends Color> {
  constructor(private readonly colors: T[] = []) {}
  find(name: string): T | undefined {
    return this.colors.find((c) => c.name === name);
  }
}
```

```python
# Python
from dataclasses import dataclass

@dataclass
class Color:
    name: str
    hex: str = "#000000"

def contrast(a: float, b: float) -> float:
    """コントラスト比を返す"""
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)

print(f"{contrast(0.9, 0.1):.2f}")
```

```json
{
  "name": "Edo Nezu Dark",
  "type": "dark",
  "colors": {
    "editor.background": "#1a1306",
    "editor.foreground": "#cfcfcc"
  },
  "semanticHighlighting": true,
  "version": null
}
```

```yaml
# YAML
name: edo-nezu-theme
version: 1.0.0
themes:
  - label: Edo Nezu Dark
    uiTheme: vs-dark
  - label: Edo Nezu Light
    uiTheme: vs
enabled: true
count: 3
```

```bash
#!/usr/bin/env bash
# Shell
set -euo pipefail
THEME="edo-nezu"
for f in themes/*.json; do
  echo "checking ${f}"
done
npx @vscode/vsce package --out "release/${THEME}.vsix"
```

```html
<!-- HTML -->
<!DOCTYPE html>
<html lang="ja">
  <head>
    <meta charset="utf-8">
    <title>Edo Nezu</title>
  </head>
  <body class="dark" data-theme="edo-nezu">
    <p id="greeting">こんにちは &amp; ようこそ</p>
  </body>
</html>
```

```css
/* CSS */
:root {
  --bg: #1a1306;
  --accent: #5b7454;
}

.button:hover,
a[href^="https"] {
  color: var(--accent);
  border: 1px solid rgba(91, 116, 84, 0.5);
}

@media (prefers-color-scheme: light) {
  body { background: #fbf8f5; }
}
```

```sql
-- SQL
SELECT name, hex, COUNT(*) AS uses
FROM colors
WHERE theme = 'dark' AND hex LIKE '#5%'
GROUP BY name, hex
ORDER BY uses DESC
LIMIT 10;
```

```diff
- "editor.lineNumber.foreground": "#5a524c"
+ "editor.lineNumber.foreground": "#524e4d"
  "editor.background": "#1a1306"
```

```xml
<?xml version="1.0" encoding="UTF-8"?>
<color id="kenpou" hex="#1a1306">憲法黒茶 &amp; 背景</color>
```

```
言語指定なしのコードブロック
Lorem ipsum dolor sit amet.
```

~~~
チルダで囲んだコードブロック
~~~

    インデントによるコードブロック
    4 スペースで始まる行

## 表

| 左寄せ | 中央寄せ | 右寄せ | 書式あり |
| :--- | :---: | ---: | --- |
| 憲法黒茶 | `#1a1306` | 100 | **太字** |
| 苔色 | `#5b7454` | 20 | *斜体* |
| 黄朽葉 | `#d6b575` | 3 | [リンク](https://example.com) |
| 牡丹鼠 | `#d3aeb4` | 0.5 | ~~取り消し~~ |
| 縦棒のエスケープ | `a \| b` | -1 | <br>HTML |

## 区切り線

---

***

___

## HTML

<details>
<summary>折りたたみ（クリックで開く）</summary>

HTML の中の **Markdown** です。

- 箇条書き
- <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>V</kbd>

</details>

<div align="center">
  <p>中央寄せの <strong>HTML</strong> ブロック</p>
</div>

<table>
  <tr><th>HTML の表</th><th>値</th></tr>
  <tr><td>セル</td><td>1</td></tr>
</table>

<!-- HTML コメント: 表示されません -->

## 数式

インライン数式: $E = mc^2$、$a^2 + b^2 = c^2$

$$
L^* = 116 \left( \frac{Y}{Y_n} \right)^{1/3} - 16
$$

## 図（Mermaid）

```mermaid
flowchart LR
  A[憲法黒茶] --> B{ダーク?}
  B -- はい --> C[背景]
  B -- いいえ --> D[本文]
```

## エスケープと特殊文字

- エスケープ: \*アスタリスク\* \_アンダースコア\_ \# ハッシュ \[角括弧\] \`バッククォート\` \\ バックスラッシュ
- 実体参照: &copy; &amp; &lt; &gt; &quot; &#169; &#x2014; &nbsp;
- 絵文字（ショートコード）: :smile: :tada: :+1:
- 絵文字（文字）: 🎨 🌸 🍵
- 全角記号: 「かぎ括弧」『二重かぎ括弧』（丸括弧）【隅付き括弧】

## 脚注

脚注付きの文章です[^1]。名前付きの脚注もあります[^note]。

[^1]: 1 つ目の脚注です。
[^note]: 名前付きの脚注です。
    インデントで複数行にできます。

## 長い行

Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. 吾輩は猫である。名前はまだ無い。どこで生れたかとんと見当がつかぬ。何でも薄暗いじめじめした所でニャーニャー泣いていた事だけは記憶している。
