#!/bin/bash
# 配色確認用のテストファイルを作成します。
# 使い方: ./scripts/make-temporary-testfiles.sh
set -e

# スクリプトの場所を基準にするので、どこから実行してもよい
SRC_DIR="$(cd "$(dirname "$0")/.." && pwd)/test/src"

# gitignore対象ファイルの配色確認用テストファイルを作成します。
# git登録するとgitignore対象ファイルの確認ができなくなるため、コミットしないこと。
# 作成するファイルは test/src/.gitignore で無視されます。
mkdir -p "${SRC_DIR}/ignored"
echo "gitignore確認用テストファイル（gitコミットしないこと）" > "${SRC_DIR}/ignored/ignored.txt"
echo "gitignore確認用テストファイル（gitコミットしないこと）" > "${SRC_DIR}/test.log"

echo "以下ファイルを作成しました:"
echo "  ${SRC_DIR}/ignored/ignored.txt"
echo "  ${SRC_DIR}/test.log"
