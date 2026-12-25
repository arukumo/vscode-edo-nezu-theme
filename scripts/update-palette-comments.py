#!/usr/bin/env python3
"""テーマ JSON 冒頭の「使用色パレット」コメントを、実際の設定値から作り直す。

各行は `// #hex: 和名【役目】（代表項目）` の形。役目の一覧と並び順は SECTIONS で定義し、
ダーク・ライトで共通にしている。色は各役目の代表キーの設定値から引き、和名は今のパレット
コメントから引く（新しい色を使うときは、先にパレットコメントへ `// #hex: 和名（…）` の行を
足しておく）。

使い方（リポジトリのどこからでも可）:
  python3 scripts/update-palette-comments.py          # プレビューを表示（ファイルは変えない）
  python3 scripts/update-palette-comments.py write    # 両テーマのパレットコメントを書き換える
"""
import os
import re,json,sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
# (役目, 代表項目, 色を引くキー)  ※キーが "token:名前" なら tokenColors から
SECTIONS=[
('1. 背景階層',[
 ('背景・基準','エディタ / フォーカスのないアクティブタブ','editor.background'),
 ('背景・アクティブタブ','アクティブタブ','tab.activeBackground'),
 ('背景・サイドバー','サイドバー / ステータスバー / メニュー / ホバー / サジェスト / クイック入力','sideBar.background'),
 ('背景・タイトルバー','タイトルバー','titleBar.activeBackground'),
 ('背景・アクティビティバー','アクティビティバー','activityBar.background'),
 ('背景・パネル','パネル','panel.background'),
 ('背景・タブバー','タブの並ぶ帯 / タブなしヘッダ','editorGroupHeader.tabsBackground'),
 ('背景・非アクティブタブ','非アクティブタブ','tab.inactiveBackground'),
 ('背景・非フォーカス非アクティブタブ','フォーカスのないグループの非アクティブタブ','tab.unfocusedInactiveBackground'),
 ('背景・入力欄','入力欄 / ドロップダウン','input.background'),
 ('背景・リスト選択','リストの選択行','list.activeSelectionBackground'),
 ('背景・メニュー選択','メニュー選択 / サジェスト選択 / クイック入力選択 / セカンダリボタン','menu.selectionBackground'),
 ('背景・リスト非アクティブ選択','フォーカスのないリストの選択行','list.inactiveSelectionBackground'),
]),
('2. 構文・シンタックス主要色',[
 ('構文・本文','本文 / データ実値 / 演算子 / ターミナル文字','editor.foreground'),
 ('構文・予約語','予約語 / 構文骨格 / HTML・XML タグ名 / サジェスト強調','token:Keywords, Built-ins, and Tag Names'),
 ('構文・コメント','コメント / 引用','token:Comments'),
 ('構文・文字列','文字列 / キー / 属性値','token:Strings and Data Keys'),
 ('構文・属性名','HTML・XML 属性名 / 実体参照','token:HTML/XML Attribute Names and Entities'),
 ('構文・数値','数値 / 定数','token:Numbers and Constants'),
 ('構文・見出し','Markdown 見出し / 太字 / リスト記号','token:Markdown Headings, Bold, and List Bullets'),
 ('構文・CSS クラス','CSS クラス / セレクタ','token:CSS Classes and Tags'),
 ('構文・正規表現','正規表現','token:string.regexp'),
 ('構文・エラー','構文エラー','token:invalid'),
 ('構文・タグ記号','タグ記号「< > /」','token:punctuation.definition.tag'),
]),
('3. UI テキスト・境界',[
 ('文字・UI 標準','UI 前景色 / ステータスバー文字','foreground'),
 ('文字・メニュー','メニュー / ホバー / サジェスト / クイック入力の文字','menu.foreground'),
 ('文字・アクティブ','アクティブタブ文字 / 入力文字','tab.activeForeground'),
 ('文字・選択中','リスト・メニュー・サジェストの選択中の文字','list.activeSelectionForeground'),
 ('文字・ボタン','ボタン文字','button.foreground'),
 ('文字・アクティビティバー','アクティビティバーの選択中・ホバーのアイコン','modernActivityBarItem.activeForeground'),
 ('文字・非アクティブ','非アクティブタブ文字 / ピッカー見出し','tab.inactiveForeground'),
 ('文字・プレースホルダー','入力欄のプレースホルダー','input.placeholderForeground'),
 ('文字・行番号','行番号','editorLineNumber.foreground'),
 ('文字・現在行番号','カーソル行の行番号','editorLineNumber.activeForeground'),
 ('境界・標準','境界線 / 枠線 / セパレータ','sideBar.border'),
 ('境界・区切り線','メニュー区切り線 / セカンダリボタンのホバー','menu.separatorBackground'),
 ('境界・サッシュ','サッシュのホバー','sash.hoverBorder'),
]),
('4. 状態・アクセント（Git / システム）',[
 ('アクセント','ボタン / バッジ / フォーカス枠 / プログレスバー / リモート','button.background'),
 ('リンク','リンク','textLink.foreground'),
 ('リンク・ホバー','リンクのホバー','textLink.activeForeground'),
 ('引用ボーダー','Markdown 引用の縦線','textBlockQuote.border'),
 ('Git・追加','Git 追加 / 未追跡 / ガター追加','gitDecoration.addedResourceForeground'),
 ('Git・変更','Git 変更 / ガター変更','gitDecoration.modifiedResourceForeground'),
 ('Git・削除','Git 削除 / ガター削除','gitDecoration.deletedResourceForeground'),
 ('Git・リネーム','Git リネーム / サブモジュール','gitDecoration.renamedResourceForeground'),
 ('Git・競合','Git 競合','gitDecoration.conflictingResourceForeground'),
 ('Git・無視','Git 無視','gitDecoration.ignoredResourceForeground'),
 ('デバッグ','デバッグ中のステータスバー','statusBar.debuggingBackground'),
 ('実行マーク・成功','ターミナルのコマンド成功マーク','terminalCommandDecoration.successBackground'),
 ('実行マーク・失敗','ターミナルのコマンド失敗マーク','terminalCommandDecoration.errorBackground'),
 ('実行マーク・既定','ターミナルのコマンド実行マーク','terminalCommandDecoration.defaultBackground'),
]),
('5. ターミナル（ANSI カラー）',[(('明' if p else '')+j,None,'terminal.ansi'+p+k) for k,j in [('Black','黒'),('Red','赤'),('Green','緑'),('Yellow','黄'),('Blue','青'),('Magenta','マゼンタ'),('Cyan','シアン'),('White','白')] for p in ('','Bright')]),
('6. アルファ値・透過',[
 ('透過・選択範囲','選択範囲 / 同じ文字列のハイライト / 非アクティブ選択','editor.selectionBackground'),
 ('透過・現在行','カーソル行のハイライト','editor.lineHighlightBackground'),
 ('透過・単語ハイライト','カーソル位置の単語のハイライト','editor.wordHighlightBackground'),
 ('透過・検索一致','検索一致のハイライト','editor.findMatchBackground'),
 ('透過・スクロールバー','スクロールバー','scrollbarSlider.background'),
 ('透過・リストホバー','リストのホバー','list.hoverBackground'),
 ('透過・インデントガイド','インデントガイド','editorIndentGuide.background1'),
 ('透過・アクティブインデントガイド','カーソル位置のインデントガイド','editorIndentGuide.activeBackground1'),
 ('透過・アクティビティバー選択','アクティビティバーの選択中・ホバーの背景','modernActivityBarItem.hoverBackground'),
 ('透過・ターミナル選択','ターミナルの選択範囲','terminal.selectionBackground'),
 ('透過・引用背景','Markdown 引用の背景','textBlockQuote.background'),
]),
]
def build(t):
    p=f'themes/edo-nezu-{t}-color-theme.json'; s=open(p,encoding='utf-8').read()
    names={m.group(1).lower():m.group(2).strip() for m in re.finditer(r'^\s*//\s*(#[0-9a-fA-F]{6}):\s*([^（(【\n]+)',s,re.M)}
    d=json.loads(re.sub(r'^\s*//.*$','',s,flags=re.M))
    toks=d['tokenColors']
    def val(k):
        if k.startswith('token:'):
            n=k[6:]
            r=next((x for x in toks if x.get('name')==n),None) or next(x for x in toks if x.get('scope')==n)
            return r['settings']['foreground']
        return d['colors'][k]
    out=[]
    for title,roles in SECTIONS:
        out.append(f'    // --- {title} ---')
        for role,items,k in roles:
            h=val(k).lower()[:7]
            if h not in names:
                sys.exit(f'{t}: {h}（{role}）に和名がありません。パレットコメントに「// {h}: 和名（用途）」の行を足してください。')
            out.append(f'    // {h}: {names[h]}【{role}】' + (f'（{items}）' if items else ''))
        out.append('    //')
    out.append('    // #00000000: 完全透明（ボーダー非表示など）')
    return p,s,out
if __name__=='__main__':
    for t in ('dark','light'):
        p,s,out=build(t)
        if sys.argv[1:]==['write']:
            m=re.search(r'(    // =+\n    // [^\n]*使用色パレット[^\n]*\n    // =+\n)(.*?)(    // =+\n)',s,re.S)
            s=s[:m.start(2)]+'\n'.join(out)+'\n'+s[m.end(2):]
            json.loads(re.sub(r'^\s*//.*$','',s,flags=re.M)); open(p,'w',encoding='utf-8').write(s)
        else:
            print('==',t); print('\n'.join(out))
