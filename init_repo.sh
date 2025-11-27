#!/usr/bin/env bash
set -e
REPO_NAME="health-guard"
echo "Initializing local git repository..."
git init
git add .
git commit -m "chore: initial full scaffold for Health Guard"
git branch -M main
echo "Created main branch. Create a remote repo and add it as 'origin' then push:"
echo "  git remote add origin https://github.com/<you>/health-guard.git"
echo "  git push -u origin main"
