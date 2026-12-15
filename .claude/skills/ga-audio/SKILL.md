---
name: ga-audio
description: Choose audio with the style pack, then design interaction sounds, compose adaptive music and mix the browser game. Use for sound designer and composer work from the playable slice through release. Not for visual style reviews or level design.
---

# Audio direction

Read the chosen style pack, the action list and pacing, and the scene’s voice needs. Keep the
audio brief in local evidence and wire shipped audio to the game’s real input and result
frames. Record provenance in `game/assets/manifest.json`.

Sound lets the player feel the action and read its consequence while looking at the world.
A reel clutch giving under load and a fish breaking the surface should sound as different
as they look. Develop the action from the [activity-first reference](../ga-game-design/references/activity-first.md).
Every sound a player needs for a decision has an equivalent in the scene or captions. Drive
the mix from public rules state. The same rules, actions and outcome checks run headless for
agent play, and audio neither advances the simulation RNG nor leaks hidden information.

## 0. Choose the mood with the style pack

At concept choice, write down the hook's signature sound event, the main physical action,
the visible pressure signal, the payoff and what the player sees with sound off.
At style, start with [the audio packs](packs/README.md). Audition the style’s recommended
`audio.moodId` against that event and record the chosen palette in the local brief.
Use the pack's music and single licensed effects family. Give the main physical
action a distinctly audible contact that fits the scene. The game director can choose
another pack where pace or the owner’s taste calls for it.

The sound designer maps cues and speech to impact frames, owns the bus and volume
logic, and checks every important cue against its on-screen equivalent. The composer
owns the motif, pressure layers, intro, loop, outro and stingers. One builder can do both
with the staged pack. Once the first playable has rule changes and motion, record their public action events in `design/audio-events.json`. Hand the gameplay programmer event names, a public pressure input,
caption keys and how the episode resets. Hand QA a representative route and the settings
states to exercise.

| Tool path | Capability | Fallback |
| --- | --- | --- |
| `pack-audio` | Checked-in files or pinned assets with verified licence and checksum | `web-audio` effects when fetch or decode fails |
| `web-audio` | Browser Web Audio and local `Tone.js` 15.1.22 | Existing Web Audio recipes for short cues and adaptive music if `Tone.js` is unavailable |
| `ffmpeg-audio` | `npx --no-install ga doctor` detects `ffmpeg` on this host | Browser offline render and the JS BS.1770 meter |
| Generated or recorded material | An available, verified tool and approved rights and budget | The staged set and original score |
| Review | Fresh reviewer with an audible recording or playable build | Spectrogram and descriptions for structural review, owner listening for hearing-dependent judgments |

Use [the three audio lines](references/audio-lines.md) for a custom score or source.
Audio follows the same event map, mixer and review on every line.

## 1. The event table (write it before any sound)

List every **action kind** from `actions(S)` (ids without their trailing number) and every
**world event** the view consumes (`S.events[].kind`), plus win, lose, beat change and warning
thresholds. For each row: the sound recipe, the bus, its role in the hierarchy, when it fires
(on input, or at the visual impact frame), its caption, and its visual equivalent. Rules:

- Every action kind makes a sound **on input** (a UI tick at minimum), even the idle "end day".
- Each meaningful domain consequence (for example, default, shortfall or collapse) has its own
  sound family, distinct in pitch contour and timbre from success sounds (rising = good, falling
  or dissonant = bad), so a player with eyes elsewhere still knows.
- Sounds that carry information are *also* shown: no information by sound alone.
- At most one stinger at a time; stingers duck the beds.

Template and a worked example: `references/audio-md-template.md`.

## 2. Synthesis recipes

Use [SFX sets by genre family](references/genre-sfx.md) to plan contact, pressure, consequence
and ceremony audio around the core verb. [Synthesis recipes](references/recipes.md) give
oscillator types, frequencies, envelopes,
filters, durations, and the levels measured through the kit's default buses: UI tick, hover,
confirm, cancel, deny, coin, spend, thud, whoosh, warning heartbeat, success and failure
stingers, ambience bed (room tone, crowd murmur), and the adaptive music layers. Every repeated
ordinary one-shot can vary by ±50 cents of pitch and ±1.5 dB of level per play. The kit
drops repeats of the same recipe within 30 ms. Stingers use a fixed treatment by default. Variation randomness lives in the view (`Math.random`
is fine there); **never call the kernel's `rand` from audio**: it advances the game's RNG and
breaks determinism.

## 3. Music direction and ambience

Write the [music brief and cue sheet](references/music-direction.md) for the style review, before
choosing tracks or composing. Audition real reference tracks and name the specific pacing,
timbre or orchestration to learn from each. Pick one score family, write an original motif
and plan how it changes from exploration through crisis and resolution. Give title, menu,
explore, tension, crisis, win, loss, every public phase and each staged ceremony a cue.
Keep the score below the sound of the player's actions and the world answering them.

Read the chosen [campaign structure](../ga-game-design/structures/README.md) and make a
row per played level ID. Use `tension` as that beat's starting intensity and
`rest.active` and `rest.activity` to decide when to thin the bed and how long to leave
space for the recovery action. Trigger escalation from visible pressure, such as a
worsening gauge. Return to the sparse arrangement on the actual recovery or rest phase.
Give the opening one recognizable phrase and write distinct win and loss treatments.
Estimate dwell from the structure's `minutes`, then check the arrangement against
the player's actual pace and repeat actions in the slice.

Use a verified open score family, compose with the bundled synthesis kit, or generate
variations of one approved motif with a host audio tool. For distinct cues, crossfade on
the shared audio clock at a bar line. Use the music probe to establish coverage and timing.

Use [adaptive music and ceremony cues](references/adaptive-music.md) to wire
`audio.music.update(__GA__.phase(), tension)` into the view. Assign phase floors and tie
tension to a signal the player can see. The score blends in bass, pulse and lead as pressure
rises. The kit supports four synthesized layers and sample-aligned decoded stems on its audio
clock. Build an ambience bed from the actual place, such as ripples at the lake edge or air
moving through the workshop.

At the visual reveal, call `audio.music.ceremony(id, options)` with a stable event ID. The
kit starts the stinger on the audio clock and ducks the beds during its tail. Score changes
can lead into a moment. Save the stinger for the moment that the world resolves.

## 4. Mix and loudness

Targets (sources and method in `references/mix-and-loudness.md`):

| Measure | Target | Basis |
|---|---|---|
| Integrated loudness, 60 s representative session | -17 LUFS, accept -20 to -14 | The cited portable-game range is -18 ±2 LKFS and the mobile range is -16 ±2 LUFS |
| True peak | ≤ -1 dBTP | True-peak meter specified in Annex 2 |
| Hierarchy (momentary max per event) | stinger ≈ coin > whoosh ≈ warn > thud > spend ≈ confirm > tick | kit measurement, tune by ear |
| Beds | ambience ≈ -25 LUFS, music ≈ -24 LUFS alone | kit measurement |
| Ducking on stingers | -8 dB, 30 ms attack, release 0.6 s | practice; tune by ear |

Route `ui, sfx, stinger, voice` into master and `amb, music` through the stinger and voice
duck stages into master. The output uses the existing compressor, makeup, limiter and trim.
Provide master, music, effects, mute and reduced audio. Give speech its own control when used.
Use scene captions for decisions players might otherwise miss.

## 5. Timing

- Input acknowledgement within 0.1 s (Nielsen's limit for "instant"): play the UI tick in the
  input handler, not in the next game tick.
- The consequence sound lands on the **visual impact frame** (coin arrives, wall cracks), not
  at the click. Sound may lag the picture slightly but must not lead it: The cited timing standard puts
  detectability at about +45 ms (sound early) and -125 ms (sound late).
- Schedule on the audio clock (`start(ctx.currentTime + dt)`), use `latencyHint:
  'interactive'`, and keep the click-to-speaker estimate (call delay + scheduling + `baseLatency`
  + `outputLatency`) at or under 100 ms.

## 6. The web platform (traps)

Use `audio.bindUnlock()` to open the audio context after the first trusted click or keydown
has had a chance to paint. Keep gameplay, settings and captions synchronous in the input handler.
Start ambience, score preparation and decoding from the ready callback
(`audio.bindUnlock(document, () => audio.music.start())` for the built-in score).
The kit retains the first ordinary cue during startup and plays it once the context is running.
Use [the web audio platform reference](references/web-audio-platform.md) for tab visibility,
device behaviour, formats, decoding and provenance.

## 7. Accessibility

`references/accessibility.md`: captions for every sound that carries information, visual
equivalents, separate volume sliders, a mute that silences completely (web accessibility criterion 1.4.2 needs a
pause/stop or an independent volume for audio that plays more than 3 s), a mono option for
panned cues, no loud surprise sounds, and settings available before the first sound.
Show subtitles by default when there is dialogue. Offer voice as an opt-in using approved
files for each voiced locale. On retry, locale change or skip, cancel pending lines and
clear their captions. Keep important cues readable with voice off.

## 8. Diagnose audio on the playable build

Before the playable checkpoint, run `ga verify <dir> --only audio` with the [live audio route](references/live-route.md).
Walk from Start and sound enable through a successful action, a costly move, both endings and Retry. Use the
same seeded actions with mute on and read the outcomes from the scene. Ask the owner to hear the signature cue
and the win and loss treatments in the existing playable checkpoint. Check repeated actions and loop joins on
the declared target devices.

`ga_harness.audio.audio_check` also runs the standalone diagnostics below in a headless
browser. Use its score sheet and A8/A9 routes for scored builds. Run the live route with a
representative 60 s mix across pressure and recovery for A7.

| Check | Passes when |
|---|---|
| A1 unlock | an AudioContext is `running` within 500 ms of the first trusted click |
| A2 no autoplay | nothing runs, plays or is audible before the first trusted input |
| A3 coverage | every action kind clicked starts a source within 250 ms and the output peak exceeds -50 dBFS within 400 ms |
| A4 latency | p95 click → `start()` ≤ 50 ms and p95 click → speaker estimate ≤ 100 ms |
| A5 mute | a focusable mute control silences output to ≤ -60 dBFS (or suspends) and restores it |
| A6 hidden tab | a hidden page suspends its contexts (advisory) |
| A7 loudness | a 60 s scripted session meters -20…-14 LUFS integrated, ≤ -1 dBTP, with explicit diagnostics for silence and clipping |
| A8 ceremonies | the prescribed real clicks reach each event and its expected stinger is present, audible and in sync with the intended impact |
| A9 music | the cue sheet covers every state and public phase, seeded clicks produce the score cues, ceremony IDs have matching A8 evidence, and cue changes use synchronized stems and bar-aligned crossfades |

Run from the repo root after installing the [Python tools](../../../../harness/py/README.md#setup-and-tests).

```sh
python -m ga_harness.audio.audio_check games/<id> --steps 30 --loudness 60 \
  --ceremonies games/<id>/qa/audio/ceremonies.json \
  --music games/<id>/qa/audio/music-cues.json --json games/<id>/qa/audio/probe.json
```

Use the [probe route format and fixture instructions](references/automated-checks.md).

## 9. Package the playable audio

Keep executable mixer code, cue maps, score data and decoded inputs the page actually
loads under `game/`. Keep the brief, rehearsal recordings, authored verification routes,
and probe reports under local `qa/` or the supplied `--evidence-dir`. If the production
workflow asks for `design/audio.md`, keep that deliverable in the making workspace.
For a standalone release, supply the finished playable package and a separate evidence
directory. The [audio sources and packaging guide](references/audio-lines.md#package-the-audio)
describes the ledger, decode and loop checks.

## Review checklist

`references/checklist.md` has the full list. Use these questions during the audio review.
1. The local audio brief has a row for every action kind and every consequence event.
2. A player with eyes closed can tell a good outcome from a costly outcome.
3. Every informative sound has a caption or visual equivalent; the game is playable muted.
4. No sound before the first gesture; mute is one click and silences completely; volume persists.
5. A7 passes; nothing clips; no single sound stands more than ~6 LU above the session.
6. No repeated sound is identical twice in a row; no loop seam is audible in 2 minutes.
7. Ambience and music never mask feedback; stingers duck them.
8. The brief ties the score to the world and the main action. The motif survives its variations,
   and A9 confirms the planned cue changes on a real route.

## Anti-patterns

- Silence on most verbs, or one beep for everything.
- `oscillator.connect(ctx.destination)` with no master bus: no mute, no limiter, no ducking.
- Abrupt gain changes (`gain.value = 0`): audible clicks. Use ramps of 5–30 ms.
- `setTargetAtTime(0, …)` for mute: it never reaches zero; A5 caught residual -58 dBFS.
- Music starting on page load, or a loud stinger on the first frame.
- Mocking sounds on repeatable failures. Give the player an audible cause to act on.
- Audio side effects inside `apply()`. The browser view plays audio for events that the rules resolve.
- Audio that uses the game's seeded RNG, or `Date.now()` for musical timing.
- Shipping WAV, or files without licence and author in the manifest.

## Sources

See the end of each reference. Key: web standards documentation Web Audio API 1.1 (autoplay "allowed to start");
The verification browser’s autoplay policy (media from major version 66, Web Audio from 71); browser API documentation Autoplay guide and Web Audio best practices;
Loudness and true-peak measurement BS.1770-5 (2023); operational guidance BS.2434 (2018); interactive entertainment mix recommendations v03.02 (2015);
Streaming loudness guidance, audiovisual timing (1998), and interface response timing (1993)
ch. 5; Web audio scheduling guidance (web.dev); the 2021 adaptive music talk
series on vertical layering; game accessibility guidance; game-platform accessibility guidance 104;
web accessibility criterion 1.4.2.
