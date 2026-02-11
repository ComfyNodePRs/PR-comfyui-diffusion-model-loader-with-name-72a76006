# Pre-Commit Checklist for GitHub

Before committing this custom node to GitHub, please verify the following.

[日本語版はこちら](PRE_COMMIT_CHECKLIST-ja.md)

## ✅ Security Check Complete

### File Content Verification

Current files have been checked:

- ✅ `__init__.py` - No sensitive information
- ✅ `README.md` - No sensitive information
- ✅ `LICENSE` - GPL-3.0 license
- ✅ `.gitignore` - Properly configured

### Excluded Files

The following will be excluded by `.gitignore`:

- `__pycache__/` directories
- `*.pyc`, `*.pyo`, `*.pyd` files
- `.env` files
- `*.key`, `*.pem` private key files
- IDE configuration files (`.vscode/`, `.idea/`)

## 🔧 Git Hooks Setup

### Windows Environment

```cmd
setup-git-hooks.bat
```

### Linux/Mac Environment

```bash
chmod +x .git-hooks/pre-commit
git config core.hooksPath .git-hooks
```

## 📝 Commit Procedure

### 1. Initialize Git Repository (if not already done)

```cmd
cd ComfyUI\custom_nodes\comfyui-diffusion-model-loader-with-name
git init
```

### 2. Configure Git Hooks

```cmd
setup-git-hooks.bat
```

### 3. Add Files

```cmd
git add .
```

### 4. Check Status

```cmd
git status
```

The following files should be staged:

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

The following should be **excluded**:

- `__pycache__/`
- `*.pyc`

### 5. Commit

```cmd
git commit -m "Initial commit: UNET Loader with Name custom node"
```

The pre-commit hook will automatically run and check for sensitive information.

### 6. Create GitHub Repository

Create a new repository on GitHub:

- Repository name: `comfyui-diffusion-model-loader-with-name`
- Description: ComfyUI custom node that loads UNET models with name output
- Public/Private: Your choice
- Do not add README, .gitignore, or license (they already exist)

### 7. Add Remote Repository and Push

```cmd
git remote add origin https://github.com/YOUR_USERNAME/comfyui-diffusion-model-loader-with-name.git
git branch -M main
git push -u origin main
```

## 🚨 Important Notes

### If Sensitive Information is Detected

If the pre-commit hook detects sensitive information:

1. Check the relevant file
2. Remove sensitive information or move it to environment variables
3. Try committing again

### Bypassing the Hook (Not Recommended)

```cmd
git commit --no-verify -m "Your message"
```

⚠️ **Warning**: Before bypassing, always verify that no sensitive information
is included.

## 📋 Final Checklist

Before committing, verify:

- [ ] `__pycache__` directories are excluded
- [ ] `.pyc` files are excluded
- [ ] No API keys or tokens are included
- [ ] No passwords or private keys are included
- [ ] `.env` files are excluded
- [ ] Git Hooks are properly configured
- [ ] LICENSE file is included
- [ ] README is properly written

## ✨ Complete

Once all checks are complete, push to GitHub!

## 📚 References

- [GIT_SETUP.md](GIT_SETUP.md) - Detailed setup guide
- [CONTRIBUTING.md](CONTRIBUTING.md) - Contributing guide
- [ComfyUI Custom Nodes](https://github.com/comfyanonymous/ComfyUI) -
  ComfyUI official repository
