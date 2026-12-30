# Recall mobile story catalog

Public, static JSON content for the offline-first Recall mobile application. Contains **stories, questions, hints, and accepted answers only**; answers are intentionally readable by anyone. Do not commit application code, player information, credentials or analytics here.

The app reads [manifest.json](manifest.json) over HTTPS on launch/resume and when the player taps Check for new stories. It verifies each listed pack's SHA-256 and structure before importing; it retains its downloaded stories locally. The 12 starter stories (108 questions) from the original Recall prototype are also bundled in the app so the initial installation is usable offline.

## Publish a new pack
1. Create an original story in a new JSON array under `packs/` (e.g. `packs/winter-v1.json`). Copy the structure of an existing story, use a globally unique permanent identifier, and supply the 3 intervals (1, 7, 30) with exactly 3 distinct questions each: easy multiple choice, medium multiple choice, hard typed. Include the authored answer, choices OR aliases/exact, and hint. Typed answers must be concrete 1–3-word facts; include the canonical answer among aliases. Proofread every answer against the text and ensure hints do not give it away.
2. Validate with `python tools/validate.py` (after listing the new pack).
3. Append a new manifest entry with unique pack ID, integer version, relative path and SHA-256 of the **exact committed bytes**. Generate with `python -c "import hashlib;print(hashlib.sha256(open('packs/winter-v1.json','rb').read()).hexdigest())"`.
4. Commit pack and updated manifest together on main. The app imports additions automatically. GitHub raw caching may delay appearance briefly.

Treat published story IDs and pack contents as immutable. Do not edit an existing story under the same ID: it may be attached to someone's active schedule or completed scores. Publish revisions under a new story ID and a new pack/version; old content remains usable on devices. Do not remove old pack entries if new devices should receive them. The app refuses conflicting duplicate IDs. No app release, server or database is required to publish new packs.
