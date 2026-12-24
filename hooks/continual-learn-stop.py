"""Decide whether a stop event should start continual-learn.

Reads Cursor/Grok stop-hook JSON from stdin and writes a JSON object to stdout.
When the cadence is met, the object contains followup_message.
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
from typing import Any

DEFAULT_MIN_TURNS = 10
DEFAULT_MIN_MINUTES = 120
STATE_RELATIVE = Path(".context") / "agent-toolbox" / "continual-learn" / "state.json"
FOLLOWUP_MESSAGE = (
    "Run the `continual-learn` skill now. Read only new or changed transcripts, "
    "keep lessons that meet the skill's bar, encode enforceable rules as checks "
    "before writing prose, and write only short unencodable facts to AGENTS.md. "
    "If nothing qualifies, say so in one sentence."
)


def env_int(name: str, fallback: int) -> int:
    raw = os.environ.get(name)
    if not raw:
        return fallback
    try:
        value = int(raw)
    except ValueError:
        return fallback
    return value if value > 0 else fallback


def workspace_root(payload: dict[str, Any]) -> Path:
    for key in ("CURSOR_PROJECT_DIR", "GROK_PROJECT_DIR", "WORKSPACE_ROOT"):
        value = os.environ.get(key)
        if value:
            return Path(value)
    for key in ("workspace_root", "cwd", "project_dir"):
        value = payload.get(key)
        if isinstance(value, str) and value:
            return Path(value)
    return Path.cwd()


def load_state(path: Path) -> dict[str, Any]:
    fallback = {
        "version": 1,
        "lastRunAtMs": 0,
        "turnsSinceLastRun": 0,
        "lastTranscriptMtimeMs": None,
        "lastProcessedGenerationId": None,
    }
    if not path.is_file():
        return fallback
    try:
        parsed = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return fallback
    if not isinstance(parsed, dict) or parsed.get("version") != 1:
        return fallback
    fallback.update({k: parsed.get(k, fallback[k]) for k in fallback})
    return fallback


def save_state(path: Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def transcript_mtime_ms(transcript_path: str | None) -> int | None:
    if not transcript_path:
        return None
    try:
        return int(Path(transcript_path).stat().st_mtime * 1000)
    except OSError:
        return None


def should_count_turn(payload: dict[str, Any]) -> bool:
    return payload.get("status") == "completed" and payload.get("loop_count") == 0


def decide(
    payload: dict[str, Any],
    state: dict[str, Any],
    now_ms: int,
    min_turns: int,
    min_minutes: int,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Return (stdout payload, next state)."""
    generation_id = payload.get("generation_id")
    if generation_id and generation_id == state.get("lastProcessedGenerationId"):
        return {}, state

    next_state = dict(state)
    next_state["lastProcessedGenerationId"] = generation_id

    counted = should_count_turn(payload)
    turns = int(next_state.get("turnsSinceLastRun") or 0) + (1 if counted else 0)
    last_run = int(next_state.get("lastRunAtMs") or 0)
    minutes_since = (
        (now_ms - last_run) // 60000 if last_run > 0 else 10**9
    )
    mtime = transcript_mtime_ms(payload.get("transcript_path"))
    last_mtime = next_state.get("lastTranscriptMtimeMs")
    advanced = mtime is not None and (last_mtime is None or mtime > last_mtime)

    trigger = (
        counted
        and turns >= min_turns
        and minutes_since >= min_minutes
        and advanced
    )
    if trigger:
        next_state["lastRunAtMs"] = now_ms
        next_state["turnsSinceLastRun"] = 0
        next_state["lastTranscriptMtimeMs"] = mtime
        return {"followup_message": FOLLOWUP_MESSAGE}, next_state

    next_state["turnsSinceLastRun"] = turns
    return {}, next_state


def run_hook(payload: dict[str, Any], now_ms: int | None = None) -> dict[str, Any]:
    root = workspace_root(payload)
    state_path = root / STATE_RELATIVE
    state = load_state(state_path)
    stdout, next_state = decide(
        payload,
        state,
        int(time.time() * 1000) if now_ms is None else now_ms,
        env_int("CONTINUAL_LEARN_MIN_TURNS", DEFAULT_MIN_TURNS),
        env_int("CONTINUAL_LEARN_MIN_MINUTES", DEFAULT_MIN_MINUTES),
    )
    save_state(state_path, next_state)
    return stdout


def self_check() -> None:
    now = 1_700_000_000_000
    base_state = {
        "version": 1,
        "lastRunAtMs": 0,
        "turnsSinceLastRun": 0,
        "lastTranscriptMtimeMs": None,
        "lastProcessedGenerationId": None,
    }
    completed = {
        "status": "completed",
        "loop_count": 0,
        "generation_id": "g1",
        "transcript_path": None,
    }

    out, state = decide(completed, dict(base_state), now, 10, 120)
    assert out == {}, "first turn must not trigger"
    assert state["turnsSinceLastRun"] == 1

    aborted = dict(completed, status="aborted", generation_id="g2")
    out, state = decide(aborted, state, now, 10, 120)
    assert out == {}
    assert state["turnsSinceLastRun"] == 1, "aborted turn must not count"

    out, state = decide(dict(completed, generation_id="g2"), state, now, 10, 120)
    assert out == {}, "duplicate generation must not trigger or recount"
    assert state["turnsSinceLastRun"] == 1

    ready_state = {
        "version": 1,
        "lastRunAtMs": now - 121 * 60000,
        "turnsSinceLastRun": 9,
        "lastTranscriptMtimeMs": 1,
        "lastProcessedGenerationId": "old",
    }
    missing_transcript = dict(completed, generation_id="g3")
    out, _ = decide(missing_transcript, ready_state, now, 10, 120)
    assert out == {}, "missing transcript mtime must not trigger"

    transcript = Path(__file__).with_name("_self_check_transcript.jsonl")
    transcript.write_text("{}\n", encoding="utf-8")
    try:
        trigger_payload = dict(completed, generation_id="g4", transcript_path=str(transcript))
        out, state = decide(trigger_payload, ready_state, now, 10, 120)
        assert "followup_message" in out, "ready cadence must trigger"
        assert state["turnsSinceLastRun"] == 0
    finally:
        transcript.unlink(missing_ok=True)

    too_soon = dict(ready_state, lastRunAtMs=now - 10 * 60000, lastProcessedGenerationId="old")
    transcript = Path(__file__).with_name("_self_check_transcript.jsonl")
    transcript.write_text("{}\n", encoding="utf-8")
    try:
        out, _ = decide(
            dict(completed, generation_id="g5", transcript_path=str(transcript)),
            too_soon,
            now,
            10,
            120,
        )
        assert out == {}, "minimum minutes must hold"
    finally:
        transcript.unlink(missing_ok=True)

    print("self-check passed")


def main(argv: list[str]) -> int:
    if "--self-check" in argv:
        self_check()
        return 0
    try:
        payload = json.loads(sys.stdin.read() or "{}")
        if not isinstance(payload, dict):
            payload = {}
        print(json.dumps(run_hook(payload), ensure_ascii=False))
        return 0
    except Exception as exc:  # fail open: never block the agent stop path
        print(f"[continual-learn-stop] failed: {exc}", file=sys.stderr)
        print("{}")
        return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
