# 動物園タイルゲーム（Streamlit版）

React/JSX のコードを **GitHub に置いて、そのまま Streamlit で公開しやすい構成** にしたプロジェクトです。

## 構成

- `streamlit_app.py` … Streamlit のエントリーポイント
- `zoo_tile_game.html` … ゲーム本体（HTML/CSS/JavaScript）
- `requirements.txt` … 依存関係
- `.streamlit/config.toml` … テーマ設定

## ローカル起動

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## GitHub に載せる手順

1. このフォルダ一式を GitHub リポジトリに push
2. ルートに `streamlit_app.py` と `requirements.txt` がある状態にする

## Streamlit で公開する手順

1. Streamlit のデプロイ画面から GitHub リポジトリを選ぶ
2. Main file path を `streamlit_app.py` にする
3. Deploy を実行

## 元コードからの調整点

- JSX / React Hooks 依存を外し、**単体の HTML + JavaScript** に変換
- Streamlit 上でも動かしやすいように `components.html(...)` で埋め込み
- 公開時に詰まりやすいので、**配置不能タイルは自動スキップ** するよう補強
- 1〜2人の人間 + 1〜3 CPU、合計 4 人まで対応

## 補足

Streamlit は React SPA をそのままホスティングするより、今回のように **1 ファイルの埋め込みアプリ** にした方が公開が簡単です。
