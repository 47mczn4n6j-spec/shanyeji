#!/bin/bash
# Render Build Command 只需填一行：bash build.sh
# 把构建步骤固化在仓库里，避免控制台粘贴长命令被截断/混入脏字符
# （历史事故：collectstatic 被截断成 collect → Unknown command）
set -o errexit
set -o pipefail
cd "$(dirname "$0")"

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput

echo "BUILD_OK: pip install + collectstatic + migrate 全部完成"
