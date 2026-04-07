#!/bin/bash

set -e

echo "Installing frecli..."

# Get the directory where this script lives (the repo root)
FRECLI_DIR="$(cd "$(dirname "$0")" && pwd)"
FRECLI_BIN="$FRECLI_DIR/.venv/bin/frecli"
HOOK_SOURCE="$FRECLI_DIR/scripts/hook.zsh"

# 1. Create venv if it doesn't exist
if [ ! -d "$FRECLI_DIR/.venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$FRECLI_DIR/.venv"
else
    echo "Virtual environment already exists."
fi

# 2. Install dependencies
echo "Installing dependencies..."
"$FRECLI_DIR/.venv/bin/pip" install -e "$FRECLI_DIR" --quiet

# 3. Replace placeholder in hook.zsh with actual binary path
echo "Configuring shell hook..."
sed -i '' "s|__FRECLI_BIN_PATH__|$FRECLI_BIN|g" "$HOOK_SOURCE"

# 4. Check if hook is already sourced in .zshrc
ZSHRC="$HOME/.zshrc"
SOURCE_LINE="source $HOOK_SOURCE"

if grep -qF "$HOOK_SOURCE" "$ZSHRC" 2>/dev/null; then
    echo "Shell hook already in .zshrc"
else
    echo "" >> "$ZSHRC"
    echo "# frecli - command frequency tracker" >> "$ZSHRC"
    echo "$SOURCE_LINE" >> "$ZSHRC"
    echo "Added hook to .zshrc"
fi

echo ""
echo "frecli installed successfully!"
echo "Run 'source ~/.zshrc' or open a new terminal to start tracking."
echo "Type 'fr' to open the command selector."
