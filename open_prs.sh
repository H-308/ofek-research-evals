#!/usr/bin/env bash
# Pushes this repo to GitHub, sets the Langfuse secrets, and opens the two PRs of step 6.
# Needs: gh (logged in: gh auth login), and the Langfuse keys in .env.
#   bash open_prs.sh <repo-name>
# Before running: python build_dataset.py  (the CI gate runs on the Langfuse dataset, 30 items)
set -euo pipefail
REPO="${1:-ofek-research-evals}"
set -a; source .env; set +a
gh repo create "$REPO" --public --source . --remote origin --push   # pushes main
gh secret set LANGFUSE_PUBLIC_KEY --body "$LANGFUSE_PUBLIC_KEY"
gh secret set LANGFUSE_SECRET_KEY --body "$LANGFUSE_SECRET_KEY"
git push origin pr1-activate-v3 pr2-drop-gap-rule
gh pr create --base main --head pr1-activate-v3 --title "Activate prompt v3" \
  --body "ACTIVE = v3. Expected: the eval gate passes (26/30 tasks, all thresholds met)."
gh pr create --base main --head pr2-drop-gap-rule --title "v3: shorten the prompt (drop the 'say what you did not find' rule)" \
  --body "Removes one rule from v3. Expected: the eval gate blocks it (no_fabrication 0.0, regression on u01-u04, m08)."
echo "Done. Open the PRs: gh pr list --web"
