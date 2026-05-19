#!/bin/bash
# ============================================================
# GitHub Push Script — Rugged Cross Defense LLC MCP Agents
# Run this script locally after cloning this workspace
# ============================================================

# STEP 1: Set your GitHub username
GITHUB_USER="YOUR_GITHUB_USERNAME"

# STEP 2: Paste your GitHub Personal Access Token (PAT) below
# Required scopes: repo (full), workflow
# Generate at: https://github.com/settings/tokens
GITHUB_PAT="YOUR_GITHUB_PAT_HERE"

# ============================================================
# Do not modify below this line
# ============================================================

REPOS=("cmmc-scoping-advisor" "cmmc-policy-writer")

for REPO in "${REPOS[@]}"; do
  echo ""
  echo "=============================================="
  echo "Creating and pushing: $REPO"
  echo "=============================================="

  # Create the GitHub repo via API
  echo "Creating repo on GitHub..."
  CREATE_RESPONSE=$(curl -s -w "%{http_code}" -o /tmp/gh_create_response.json \
    -X POST \
    -H "Authorization: token $GITHUB_PAT" \
    -H "Accept: application/vnd.github.v3+json" \
    https://api.github.com/user/repos \
    -d "{
      \"name\": \"$REPO\",
      \"description\": \"CMMC MCP Server — Rugged Cross Defense LLC\",
      \"private\": false,
      \"auto_init\": false
    }")

  HTTP_CODE="${CREATE_RESPONSE: -3}"

  if [ "$HTTP_CODE" == "201" ]; then
    echo "Repo created successfully."
  elif [ "$HTTP_CODE" == "422" ]; then
    echo "Repo already exists — pushing to existing repo."
  else
    echo "Warning: Unexpected response $HTTP_CODE — check PAT permissions."
    cat /tmp/gh_create_response.json
  fi

  # Push the local repo
  cd "/home/claude/$REPO" 2>/dev/null || {
    echo "ERROR: Directory /home/claude/$REPO not found."
    echo "Copy the repo directory to your local machine first."
    continue
  }

  git branch -M main
  git remote remove origin 2>/dev/null || true
  git remote add origin "https://$GITHUB_PAT@github.com/$GITHUB_USER/$REPO.git"
  git push -u origin main

  if [ $? -eq 0 ]; then
    echo "Successfully pushed $REPO"
    echo "URL: https://github.com/$GITHUB_USER/$REPO"
  else
    echo "Push failed for $REPO — check PAT and permissions"
  fi

  cd -
done

echo ""
echo "=============================================="
echo "PUSH COMPLETE"
echo "=============================================="
echo ""
echo "Next steps — add to Claude Code MCP config:"
echo ""
echo '{'
echo '  "mcpServers": {'
echo "    \"cmmc-scoping-advisor\": {"
echo '      "command": "python",'
echo "      \"args\": [\"/path/to/cmmc-scoping-advisor/server.py\"]"
echo '    },'
echo "    \"cmmc-policy-writer\": {"
echo '      "command": "python",'
echo "      \"args\": [\"/path/to/cmmc-policy-writer/server.py\"]"
echo '    }'
echo '  }'
echo '}'
