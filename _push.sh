#!/usr/bin/env bash
# 提交并推送 cmmlu-inspect 的 CI 修复
set -e
cd /e/DSHPersonalAI/_publish_repos/cmmlu-inspect
export GIT_SSH_COMMAND="ssh -o BatchMode=yes -o ConnectTimeout=15 -o StrictHostKeyChecking=accept-new"

git add -A
if git diff --cached --quiet; then
  echo "nothing to commit"
else
  git commit -q -F - <<'MSG'
Fix CI: install the package before importing the task

The data-integrity job imported the Inspect task but never installed
inspect_ai, so the import failed with ModuleNotFoundError.
pip install -e . also verifies the package itself installs cleanly.
MSG
  echo "commit: $(git log --oneline | head -1)"
fi

git push origin main 2>&1 | tail -2 | head -1
echo pushed
