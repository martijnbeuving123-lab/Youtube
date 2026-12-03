#!/bin/bash
# Link the repo's voice profile to where the yt-* skills look for it.
mkdir -p "$HOME/.claude/youtube"
ln -sf "$CLAUDE_PROJECT_DIR/.claude/youtube/voice.md" "$HOME/.claude/youtube/voice.md"

# Warm the npm cache for the pinned HyperFrames CLI and the Wikimedia search connector,
# in the background so the session starts at once. No account, telemetry off.
(
  export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1
  node "$CLAUDE_PROJECT_DIR/.claude/skills/hyperframes/scripts/plugin-cli.mjs" --cli-version 0.10.10 --version
  npm cache add wikimedia-image-search-mcp@1.0.2
) >/dev/null 2>&1 &
exit 0
