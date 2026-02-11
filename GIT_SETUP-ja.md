# Git セットアップガイド

このカスタムノードをGitHubにコミットする前に、以下の手順でセキュリティチェックを設定してください。

## 1. .gitignoreの確認

`.gitignore`ファイルが作成されています。以下のファイルが除外されます：

- `__pycache__/` - Pythonキャッシュファイル
- `*.pyc`, `*.pyo` - コンパイル済みPythonファイル
- `.env` - 環境変数ファイル
- `*.key`, `*.pem` - 秘密鍵ファイル
- その他のセンシティブファイル

## 2. Pre-commitフックのセットアップ

### Windows環境（推奨）

Pythonスクリプト版を使用します：

```cmd
cd ComfyUI\custom_nodes\comfyui-diffusion-model-loader-with-name
git init
copy .git-hooks\pre-commit.py .git\hooks\pre-commit
```

### Linux/Mac環境

シェルスクリプト版を使用します：

```bash
cd ComfyUI/custom_nodes/comfyui-diffusion-model-loader-with-name
git init
cp .git-hooks/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## 3. Pre-commitフックの動作

コミット時に以下をチェックします：

### センシティブ情報の検出

- パスワード
- APIキー
- トークン
- 秘密鍵
- クレジットカード番号
- その他の機密情報

### 除外ファイルの検出

- `__pycache__`
- `.pyc`, `.pyo`ファイル
- `.env`ファイル
- 秘密鍵ファイル

## 4. 初回コミット

```cmd
cd ComfyUI\custom_nodes\comfyui-diffusion-model-loader-with-name
git init
git add .
git commit -m "Initial commit: UNET Loader with Name custom node"
```

## 5. GitHubリポジトリへのプッシュ

```cmd
git remote add origin https://github.com/YOUR_USERNAME/comfyui-diffusion-model-loader-with-name.git
git branch -M main
git push -u origin main
```

## 6. フックをバイパスする場合

誤検知の場合は、以下のコマンドでフックをバイパスできます：

```cmd
git commit --no-verify -m "Your commit message"
```

⚠️ **注意**: バイパスする前に、本当にセンシティブ情報が含まれていないか確認してください。

## 7. 現在のファイル確認

コミット前に、以下のコマンドで現在のファイルを確認できます：

```cmd
git status
git diff --cached
```

## トラブルシューティング

### フックが実行されない場合

1. `.git/hooks/pre-commit`ファイルが存在するか確認
2. Windows環境では、Pythonスクリプト版（`.py`）を使用
3. 実行権限を確認（Linux/Mac）

### 誤検知が多い場合

`.git-hooks/pre-commit.py`の`SENSITIVE_PATTERNS`を編集して、パターンを調整できます。
