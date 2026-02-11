#!/usr/bin/env python3
"""
Pre-commit hook to check for sensitive information
"""
import re
import subprocess
import sys

# センシティブ情報のパターン
SENSITIVE_PATTERNS = [
    (r'password\s*=\s*[\'"][^\'"]+[\'"]', 'Password'),
    (r'api[_-]?key\s*=\s*[\'"][^\'"]+[\'"]', 'API Key'),
    (r'secret\s*=\s*[\'"][^\'"]+[\'"]', 'Secret'),
    (r'token\s*=\s*[\'"][^\'"]+[\'"]', 'Token'),
    (r'aws_access_key_id', 'AWS Access Key'),
    (r'aws_secret_access_key', 'AWS Secret Key'),
    (r'private[_-]?key', 'Private Key'),
    (r'-----BEGIN (RSA |DSA )?PRIVATE KEY-----', 'Private Key Block'),
    (r'sk-[a-zA-Z0-9]{32,}', 'OpenAI API Key'),
    (r'\b[0-9]{12,16}\b', 'Credit Card Number'),
    (r'Bearer [a-zA-Z0-9\-._~+/]+', 'Bearer Token'),
]

# 除外するファイルパターン
EXCLUDED_PATTERNS = [
    '__pycache__',
    '.pyc',
    '.pyo',
    '.pyd',
    '.env',
    '.key',
    '.pem',
]


def get_staged_files():
    """ステージングされたファイルのリストを取得"""
    try:
        result = subprocess.run(
            ['git', 'diff', '--cached', '--name-only', '--diff-filter=ACM'],
            capture_output=True,
            text=True,
            check=True
        )
        return [f for f in result.stdout.strip().split('\n') if f]
    except subprocess.CalledProcessError:
        return []


def check_sensitive_info(file_path):
    """ファイル内のセンシティブ情報をチェック"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        findings = []
        for pattern, name in SENSITIVE_PATTERNS:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                line_num = content[:match.start()].count('\n') + 1
                findings.append((name, line_num, match.group()))

        return findings
    except (IOError, UnicodeDecodeError, OSError) as e:
        print(f"⚠️  Warning: Could not read {file_path}: {e}")
        return []


def check_excluded_patterns(file_path):
    """除外パターンに一致するかチェック"""
    for pattern in EXCLUDED_PATTERNS:
        if pattern in file_path:
            return True
    return False


def main():
    """Main function to run pre-commit checks"""
    print("Running pre-commit checks...")

    files = get_staged_files()
    if not files:
        print("No files to check.")
        return 0

    print("Checking staged files for sensitive information...")

    found_sensitive = False
    found_excluded = False

    for file_path in files:
        # フックスクリプト自体は除外（パターン定義を含むため）
        if file_path.startswith('.git-hooks/'):
            continue
            
        # 除外パターンチェック
        if check_excluded_patterns(file_path):
            print(f"X ERROR: Excluded file pattern found: {file_path}")
            print("   This file should be in .gitignore")
            found_excluded = True
            continue

        # センシティブ情報チェック
        findings = check_sensitive_info(file_path)
        if findings:
            print(f"X Potential sensitive information found in: {file_path}")
            for name, line_num, match in findings:
                print(f"  Pattern matched: {name}")
                print(f"{line_num}:    {match[:80]}")
            found_sensitive = True

    if found_excluded:
        print("")
        print("=" * 40)
        print("X Pre-commit check FAILED")
        print("  Excluded files detected")
        print("=" * 40)
        return 1

    if found_sensitive:
        print("")
        print("=" * 40)
        print("X Pre-commit check FAILED")
        print("  Please review and remove sensitive information")
        print("  To bypass this check (NOT recommended): git commit --no-verify")
        print("=" * 40)
        return 1

    print("✓ Pre-commit check PASSED")
    return 0


if __name__ == '__main__':
    sys.exit(main())
