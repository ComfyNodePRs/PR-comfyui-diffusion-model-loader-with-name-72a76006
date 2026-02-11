# Contributing Guide

Thank you for your interest in contributing to this project!

[日本語版はこちら](CONTRIBUTING-ja.md)

## Development Environment Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd comfyui-diffusion-model-loader-with-name
```

### 2. Configure Git Hooks

To prevent accidental commits of sensitive information, please set up the pre-commit hook:

Windows:
```cmd
setup-git-hooks.bat
```

Linux/Mac:
```bash
chmod +x .git-hooks/pre-commit
git config core.hooksPath .git-hooks
```

## Pre-Commit Checks

The pre-commit hook checks for:

- Sensitive information (API keys, tokens, passwords)
- Private keys and credential files
- `__pycache__` directories and `.pyc` files
- Other unwanted files

## Bypassing Checks

**Not recommended**, but if you need to skip checks in an emergency:

```bash
git commit --no-verify
```

## Coding Standards

- Use Python 3.10 or higher
- Follow ComfyUI's new node definition format using `comfy_api.latest`
- Comply with GPL-3.0 license

## Reporting Issues

Please report bugs and feature requests via GitHub Issues.

## Pull Requests

1. Fork and create a branch
2. Make your changes
3. Run tests
4. Create a pull request

## License

By contributing to this project, you agree that your contributions will be licensed under the GPL-3.0 license.
