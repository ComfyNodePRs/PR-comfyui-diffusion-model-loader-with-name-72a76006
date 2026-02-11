# Contributing Guide

このプロジェクトへの貢献に興味を持っていただきありがとうございます。

## 開発環境のセットアップ

### 1. リポジトリのクローン

```bash
git clone <repository-url>
cd comfyui-diffusion-model-loader-with-name
```

### 2. Git Hooksの設定

センシティブ情報の誤コミットを防ぐため、pre-commitフックを設定してください：

Windows:

```cmd
setup-git-hooks.bat
```

Linux/Mac:

```bash
chmod +x .git-hooks/pre-commit
git config core.hooksPath .git-hooks
```

## コミット前のチェック

pre-commitフックは以下をチェックします：

- APIキー、トークン、パスワードなどのセンシティブ情報
- 秘密鍵やクレデンシャルファイル
- `__pycache__`ディレクトリや`.pyc`ファイル
- その他の不要なファイル

## チェックをバイパスする場合

**推奨されませんが**、緊急時にチェックをスキップする場合：

```bash
git commit --no-verify
```

## コーディング規約

- Python 3.10以上を使用
- ComfyUIの`comfy_api.latest`を使用した新しいノード定義形式に従う
- GPL-3.0ライセンスを遵守

## 問題の報告

バグや機能リクエストは、GitHubのIssuesで報告してください。

## プルリクエスト

1. フォークしてブランチを作成
2. 変更を加える
3. テストを実行
4. プルリクエストを作成

## ライセンス

このプロジェクトに貢献することで、あなたの貢献がGPL-3.0ライセンスの下でライセンスされることに同意したものとみなされます。
