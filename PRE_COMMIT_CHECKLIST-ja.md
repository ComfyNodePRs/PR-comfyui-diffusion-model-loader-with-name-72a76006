# GitHubコミット前チェックリスト

このカスタムノードをGitHubにコミットする前に、以下を確認してください。

## ✅ セキュリティチェック完了

### ファイル内容の確認

現在のファイルをチェックした結果：

- ✅ `__init__.py` - センシティブ情報なし
- ✅ `README.md` - センシティブ情報なし
- ✅ `LICENSE` - GPL-3.0ライセンス
- ✅ `.gitignore` - 適切に設定済み

### 除外されるファイル

`.gitignore`により以下が除外されます：

- `__pycache__/` ディレクトリ
- `*.pyc`, `*.pyo`, `*.pyd` ファイル
- `.env` ファイル
- `*.key`, `*.pem` 秘密鍵ファイル
- IDEの設定ファイル (`.vscode/`, `.idea/`)

## 🔧 Git Hooksのセットアップ

### Windows環境

```cmd
setup-git-hooks.bat
```

### Linux/Mac環境

```bash
chmod +x .git-hooks/pre-commit
git config core.hooksPath .git-hooks
```

## 📝 コミット手順

### 1. Gitリポジトリの初期化（まだの場合）

```cmd
cd ComfyUI\custom_nodes\comfyui-diffusion-model-loader-with-name
git init
```

### 2. Git Hooksの設定

```cmd
setup-git-hooks.bat
```

### 3. ファイルの追加

```cmd
git add .
```

### 4. 状態確認

```cmd
git status
```

以下のファイルがステージングされるはずです：

- `.gitignore`
- `.git-hooks/pre-commit`
- `.git-hooks/pre-commit.py`
- `__init__.py`
- `CONTRIBUTING.md`
- `GIT_SETUP.md`
- `LICENSE`
- `PRE_COMMIT_CHECKLIST.md`
- `README.md`
- `setup-git-hooks.bat`

以下は**除外**されます：

- `__pycache__/`
- `*.pyc`

### 5. コミット

```cmd
git commit -m "Initial commit: UNET Loader with Name custom node"
```

pre-commitフックが自動的に実行され、センシティブ情報をチェックします。

### 6. GitHubリポジトリの作成

GitHubで新しいリポジトリを作成してください：

- リポジトリ名: `comfyui-diffusion-model-loader-with-name`
- 説明: ComfyUI custom node that loads UNET models with name output
- Public/Private: お好みで選択
- README, .gitignore, licenseは追加しない（既に存在するため）

### 7. リモートリポジトリの追加とプッシュ

```cmd
git remote add origin https://github.com/YOUR_USERNAME/comfyui-diffusion-model-loader-with-name.git
git branch -M main
git push -u origin main
```

## 🚨 注意事項

### センシティブ情報が検出された場合

pre-commitフックがセンシティブ情報を検出した場合：

1. 該当ファイルを確認
2. センシティブ情報を削除または環境変数に移動
3. 再度コミットを試行

### フックをバイパスする場合（非推奨）

```cmd
git commit --no-verify -m "Your message"
```

⚠️ **警告**: バイパスする前に、必ずセンシティブ情報が含まれていないことを確認してください。

## 📋 最終確認

コミット前に以下を確認：

- [ ] `__pycache__`ディレクトリが除外されている
- [ ] `.pyc`ファイルが除外されている
- [ ] APIキーやトークンが含まれていない
- [ ] パスワードや秘密鍵が含まれていない
- [ ] `.env`ファイルが除外されている
- [ ] Git Hooksが正しく設定されている
- [ ] LICENSEファイルが含まれている
- [ ] READMEが適切に記述されている

## ✨ 完了

すべてのチェックが完了したら、GitHubにプッシュしてください！

## 📚 参考資料

- [GIT_SETUP.md](GIT_SETUP.md) - 詳細なセットアップガイド
- [CONTRIBUTING.md](CONTRIBUTING.md) - 貢献ガイド
- [ComfyUI Custom Nodes](https://github.com/comfyanonymous/ComfyUI) - ComfyUI公式リポジトリ
