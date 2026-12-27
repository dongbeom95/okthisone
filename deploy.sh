#!/bin/sh
# 사용법: ./deploy.sh "커밋 메시지"
set -e
cd "$(dirname "$0")"
python3 make.py
git add -A
git diff --cached --quiet || git commit -m "${1:-제품 목록 수정}"
git push origin main main:gh-pages
