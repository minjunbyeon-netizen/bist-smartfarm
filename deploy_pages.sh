#!/usr/bin/env bash
# docs/ 를 Cloudflare Pages(bist-2027.pages.dev)에도 올린다. GitHub Pages 는 git push 로 따로 갱신된다.
cd "$(dirname "$0")" && npx -y wrangler pages deploy docs --project-name bist-2027 --branch main --commit-dirty=true
