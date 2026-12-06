#!/usr/bin/env bash
# One-command setup for Claude Code (~/.claude/settings.json) or Codex CLI (~/.codex/config.toml)
# Docs: https://brioi.com/en/integrations/claude-code/
set -euo pipefail

echo "Select tool to configure:"
echo "  1) Claude Code CLI (~/.claude/settings.json)"
echo "  2) OpenAI Codex CLI (~/.codex/config.toml)"
read -r -p "Choice [1-2]: " choice
read -r -s -p "Enter your Brioi API key (sk-...): " api_key
echo ""

if [ -z "$api_key" ]; then
  echo "Error: API key cannot be empty." >&2
  exit 1
fi

if [ "$choice" = "1" ]; then
  read -r -p "Default model [claude-sonnet-5-5]: " model
  model=${model:-claude-sonnet-5-5}
  mkdir -p "$HOME/.claude"
  cat > "$HOME/.claude/settings.json" <<EOF
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://vip.brioi.com",
    "ANTHROPIC_API_KEY": "${api_key}",
    "ANTHROPIC_MODEL": "${model}"
  }
}
EOF
  chmod 600 "$HOME/.claude/settings.json"
  echo "Saved ~/.claude/settings.json (model: ${model}). Run 'claude' to start."
elif [ "$choice" = "2" ]; then
  read -r -p "Default model [gpt-6.2-sol]: " model
  model=${model:-gpt-6.2-sol}
  mkdir -p "$HOME/.codex"
  cat > "$HOME/.codex/config.toml" <<EOF
model = "${model}"
model_provider = "brioi"

[model_providers.brioi]
name = "Brioi"
base_url = "https://vip.brioi.com/v1"
env_key = "BRIOI_API_KEY"
wire_api = "responses"
EOF
  chmod 600 "$HOME/.codex/config.toml"
  echo "Saved ~/.codex/config.toml. Export BRIOI_API_KEY in your shell profile, then run 'codex'."
else
  echo "Invalid choice." >&2
  exit 1
fi
