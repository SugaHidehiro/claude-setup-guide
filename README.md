# claude-setup-guide

研究室向けに公開する「Claudeセットアップ再現ガイド」のリポジトリ。
ソースは `guide.md` の1枚だけ。これを編集して push すると、GitHub Actions が
HTML を生成して GitHub Pages に自動で公開する。

## 構成

```
guide.md                    ← 本文（これだけ編集する。Obsidianで編集OK）
build.py                    ← guide.md → site/index.html を生成
.github/workflows/deploy.yml← push時に build → Pages公開（自動）
guide.pdf                   ← 配布用オフラインPDF（任意・手動更新）
site/                       ← 生成物。gitには含めない
```

## 普段の更新（これだけ覚えればOK）

1. `guide.md` を編集する（Obsidianでそのまま編集できる）
2. 変更を push する

```bash
git add -A
git commit -m "ガイドを更新"
git push
```

push すると Actions が走り、1〜2分でサイトに反映される。
（Obsidian の Git プラグインを使えば、ボタン1つで commit & push もできる）

## 公開URLを作る（最初の1回だけ）

1. GitHub で空のリポジトリを作る（例: `claude-setup-guide`）。**Public** にする（無料でPagesを使うため）
2. このフォルダを push する

```bash
git remote add origin https://github.com/<ユーザー名>/claude-setup-guide.git
git branch -M main
git push -u origin main
```

3. GitHub のリポジトリ → **Settings → Pages → Build and deployment → Source** を
   **「GitHub Actions」** に設定する
4. 数分後、`https://<ユーザー名>.github.io/claude-setup-guide/` で公開される

以降は「普段の更新」をするだけで、このURLが勝手に最新化される。

## ローカルでプレビュー

```bash
pip install markdown      # 初回だけ
python build.py           # site/index.html ができる
open site/index.html      # ブラウザで確認
```

## PDFを更新したいとき（任意）

`guide.pdf` はオフライン配布用のスナップショット。中身を更新したら作り直す。
（要 weasyprint。Webサイト側は guide.md から自動更新されるので、PDFは必要なときだけでよい）
