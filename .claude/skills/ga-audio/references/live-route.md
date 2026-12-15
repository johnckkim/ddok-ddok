# Verify the live audio route

Write `qa/audio-route.json` in the making workspace or in the directory supplied with
`--evidence-dir`. Install the [Python tools](../../../../../harness/py/README.md#setup-and-tests)
and the browser used by the CLI. Set `GA_PYTHON` if the measurement dependencies are in
a virtual environment. Run `ga verify <dir> --only audio`.

Each scene opens a fresh Chromium page at its seed, at normal speed. The probe clicks
the actual controls and checks the rule status and first visible frame with the new
occurrence. It then matches that occurrence, role and cue ID to the measured cue
signal on its own gain and checks the master output around the reveal. Both endings
are required across scenes. Each scene ends with a real Retry click.

```json
{
  "version": 1,
  "mode": "on-start",
  "scenes": [
    {
      "seed": 1,
      "steps": [
        { "event": "start", "selector": "#start", "impact": "#play", "role": "ack", "cue": "open" },
        { "event": "success", "selector": "#place", "impact": "#board", "role": "contact", "cue": "seat" },
        { "event": "win", "selector": "#submit", "impact": "#result", "role": "win", "cue": "resolved" },
        { "event": "retry", "selector": "#retry", "impact": "#play", "role": "ack", "cue": "retry" }
      ]
    },
    {
      "seed": 2,
      "steps": [
        { "event": "start", "selector": "#start", "impact": "#play", "role": "ack", "cue": "open" },
        { "event": "costly", "selector": "#place", "impact": "#board", "role": "mistake", "cue": "scrape" },
        { "event": "loss", "selector": "#submit", "impact": "#result", "role": "loss", "cue": "unresolved" },
        { "event": "retry", "selector": "#retry", "impact": "#play", "role": "ack", "cue": "retry" }
      ]
    }
  ]
}
```

- For `mode: "opt-in"`, Start is quiet. Add an `enable` step immediately after Start
  with a visible indicator that sound is on, and name its cue.
- For a deliberately silent game, use `mode: "quiet"`. Keep the same clicks and
  visible impacts and omit the cue and role fields.
- Set `mute` to the focusable settings control's CSS selector if it uses a marker
  other than `[data-ga-audio="mute"]`. The suite replays each seed muted after the
  unlock gesture and checks the same visible events and outcomes.
- Add transit clicks as `{ "selector": "..." }`. Use `waitMs` for an authored beat or
  animation that needs additional time after a click. The probe observes the reveal
  directly on a rendered frame. It uses the same 45 ms lead and 125 ms lag limits as
  the ceremony probe. The route does not supply an impact timestamp.
- If the decisive reveal comes before a separate settlement screen, set `"deferred": true`
  on that win or loss step. Include the settlement click if the game requires one. The
  scene must reach the corresponding terminal status before the Retry click.
- For A7, set `loudness: true` and include an active scene that yields at least
  60 elapsed seconds of representative 48 kHz master PCM. Include both the busiest
  pressure beat and recovery. The report checks every active scene's true peak and
  clipping, and checks integrated loudness for representative captures. A9 measures
  score transitions using the [standalone score sheet](automated-checks.md#music-cue-sheet-and-routes).

## Instrument the presentation

When the consequence becomes visible, update `data-ga-audio-occurrence` on the element
named by `impact`. Use the element that shows the move, changed gauge, caption or result.
Keep every occurrence ID fresh within a scene and across its Retry, for example
`session/turn/event` with a session counter. Keep the marker on the actual reveal long
enough to paint. The visible status and occurrence must also advance while muted. For
canvas scenes use the visible caption or other on-screen equivalent.

Give the mixer the same occurrence and public role. With the bundled kit, pass
`{ event: { role, occurrence } }` to `audio.play(cue, options)`. For a custom mixer, call
`window.__GA_AUDIO_PROBE__?.observeStinger(cue, cueGain, when, end, { role, occurrence })`
when scheduling the real one-shot. Use the dedicated gain carrying the cue before it
joins the master. Route recorded effects, music and voice through that same master.

The subset report goes to `qa/subsets/audio/verification.json`. A full run includes audio
in `qa/verification.json` and the handover disclosure. The playable build digest and route
checksum pin the measurement to its inputs. A full run identifies packages without an
authored route as skipped. An explicit audio run without a route exits with `NOT_RUN`.
