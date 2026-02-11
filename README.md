# UNET Loader with Model Name

ComfyUIのカスタムノードで、UNETモデル（Diffusion Model）をロードする際にモデル名を文字列として抽出します。

## 機能

このノードは標準の`UNETLoader`（Load Diffusion Model）ノードを拡張し、以下の出力を提供します：

- **MODEL**: 通常のモデル出力
- **STRING**: モデル名（新機能）

## 使用方法

1. ノードメニューから `loaders` カテゴリを開く
2. `Load Diffusion Model (with Name)` ノードを選択
3. ドロップダウンからモデルを選択
4. 重みのデータ型を選択（デフォルト、fp8など）
5. 2つの出力を使用：
   - MODEL出力 → KSamplerなどのノードへ
   - STRING出力 → SaveImageのファイル名プレフィックスやメタデータへ

## 使用例

### ファイル名にモデル名を含める

```text
Load Diffusion Model (with Name)
  ├─ MODEL → KSampler → VAE Decode → Save Image
  └─ STRING → (Save Imageのfilename_prefixに接続)
```

これにより、生成された画像のファイル名に使用したモデル名が自動的に含まれます。

## 出力される文字列の形式

モデルファイル名が `flux1-dev-Q8_0.gguf` の場合、STRING出力は `flux1-dev-Q8_0` となります（拡張子を除いたファイル名）。

## 重みのデータ型オプション

- **default**: デフォルトの精度
- **fp8_e4m3fn**: FP8形式（E4M3）
- **fp8_e4m3fn_fast**: FP8形式（E4M3）最適化版
- **fp8_e5m2**: FP8形式（E5M2）

## インストール

このフォルダを `ComfyUI/custom_nodes/` ディレクトリに配置するだけです。
ComfyUIを再起動すると、ノードが自動的に読み込まれます。

### 開発者向け：Gitフックのセットアップ

このプロジェクトに貢献する場合、コミット前にセンシティブ情報をチェックするGitフックを設定することをお勧めします。

**方法1: セットアップスクリプトを使用（推奨）**
```bash
# Windowsの場合
setup-git-hooks.bat

# Linux/Macの場合
chmod +x .git-hooks/pre-commit
chmod +x .git-hooks/pre-commit.py
git config core.hooksPath .git-hooks
```

**方法2: 手動設定**
```bash
git config core.hooksPath .git-hooks
```

フックが正しく設定されると、コミット時に以下のチェックが自動実行されます：
- APIキー、パスワード、トークンなどのセンシティブ情報の検出
- 除外すべきファイル（`__pycache__`、`.env`など）の検出

詳細は[PRE_COMMIT_CHECKLIST.md](PRE_COMMIT_CHECKLIST.md)を参照してください。

## 互換性

- ComfyUI の最新バージョンに対応
- `comfy_api.latest` を使用した新しいノード定義形式
- 標準の`UNETLoader`と同じモデルフォルダ（`diffusion_models`）を使用

## ライセンス

このカスタムノードは、ComfyUIの`UNETLoader`実装をベースにしています。

- ライセンス: GPL-3.0
- 元のプロジェクト: [ComfyUI](https://github.com/comfyanonymous/ComfyUI)
- 元のライセンス: GPL-3.0

詳細は[LICENSE](LICENSE)ファイルを参照してください。
