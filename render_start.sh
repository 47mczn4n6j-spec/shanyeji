#!/bin/bash
# Render Start Command 只需填一行：bash render_start.sh
# 把 gunicorn 命令固化在仓库里，避免在控制台手敲时出现拼写错误
# （历史事故：shanyeji_project 笔误 → ModuleNotFoundError）
set -e
cd "$(dirname "$0")"

# 本地开发：优先使用项目 venv 里的 gunicorn
# Render：构建时 pip install 已把 gunicorn 装进系统 PATH，本段自动跳过
if [ -x ".venv/bin/gunicorn" ]; then
  export PATH="$PWD/.venv/bin:$PATH"
fi

exec gunicorn shanyaiji_project.wsgi:application --bind "0.0.0.0:${PORT:-8000}" --workers 2
