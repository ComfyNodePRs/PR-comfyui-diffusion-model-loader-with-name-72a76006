# Git Setup Guide

Before committing this custom node to GitHub, please set up security checks
following these steps.

[日本語版はこちら](GIT_SETUP-ja.md)

## 1. Check .gitignore

A `.gitignore` file has been created. The following files will be excluded:

- `__pycache__/` - Python cache files
- `*.pyc`, `*.pyo` - Compiled Python files
- `.env` - Environment variable files
- `*.key`, `*.pem` - Private key files
- Other sensitive files

## 2. Set Up Pre-commit Hook

### Windows Environment (Recommended)

Use the Python script version:

```cmd
cd ComfyUI\custom_nodes\comfyui-diffusion-model-loader-with-name
git init
copy .git-hooks\pre-commit.py .git\hooks\pre-commit
```

### Linux/Mac Environment

Use the shell script version:

```bash
cd ComfyUI/custom_nodes/comfyui-diffusion-model-loader-with-name
git init
cp .git-hooks/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## 3. Pre-commit Hook Behavior

The hook checks for the following on commit:

### Sensitive Information Detection

- Passwords
- API keys
- Tokens
- Private keys
- Credit card numbers
- Other confidential information

### Excluded File Detection

- `__pycache__`
- `.pyc`, `.pyo` files
- `.env` files
- Private key files

## 4. Initial Commit

```cmd
cd ComfyUI\custom_nodes\comfyui-diffusion-model-loader-with-name
git init
git add .
git commit -m "Initial commit: UNET Loader with Name custom node"
```

## 5. Push to GitHub Repository

```cmd
git remote add origin https://github.com/YOUR_USERNAME/comfyui-diffusion-model-loader-with-name.git
git branch -M main
git push -u origin main
```

## 6. Bypassing the Hook

If there's a false positive, you can bypass the hook with:

```cmd
git commit --no-verify -m "Your commit message"
```

⚠️ **Warning**: Before bypassing, verify that no sensitive information is
actually included.

## 7. Check Current Files

Before committing, you can check current files with:

```cmd
git status
git diff --cached
```

## Troubleshooting

### If the Hook Doesn't Execute

1. Check if `.git/hooks/pre-commit` file exists
2. On Windows, use the Python script version (`.py`)
3. Check execution permissions (Linux/Mac)

### If There Are Many False Positives

You can adjust patterns by editing `SENSITIVE_PATTERNS` in
`.git-hooks/pre-commit.py`.
