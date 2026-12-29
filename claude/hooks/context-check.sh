#!/bin/bash
# UserPromptSubmit: Working rules 4d (skill work-rules) — remind to ask about moving to a fresh session once context passes the limit.
# Context size = the last assistant turn's input tokens (fresh + cache read + cache write) in the transcript.
LIMIT="${CLAUDE_CONTEXT_FORK_LIMIT:-300000}"
transcript=$(jq -r '.transcript_path // empty')
[ -n "$transcript" ] && [ -f "$transcript" ] || exit 0
used=$(tail -n 400 "$transcript" | jq -s -r '
  [ .[] | select(.type == "assistant" and .message.usage != null) | .message.usage ] | last
  | if . == null then 0 else ((.input_tokens // 0) + (.cache_read_input_tokens // 0) + (.cache_creation_input_tokens // 0)) end' 2>/dev/null)
[ -n "$used" ] && [ "$used" -ge "$LIMIT" ] 2>/dev/null || exit 0
jq -n --arg used "$used" --arg limit "$LIMIT" '{hookSpecificOutput: {hookEventName: "UserPromptSubmit",
  additionalContext: ("Context is \($used) tokens (limit \($limit)). Working rules 4d/4e (skill work-rules, references/agents.md): before new work, bring the current step to a safe stop, write where it stands to HANDOFF.md (pause), then ASK the user one question: move to a fresh session, or /clear then /resume here. Never call start_session (proposal cards included) or hand_off_to_session before a yes; no answer = stay. A handful of tool calls left, or a run-to-the-end list = stay without asking.")}}'
