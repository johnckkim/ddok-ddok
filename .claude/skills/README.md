# 게임 제작 스킬 모음

이 저장소에서 여는 Claude Code 세션이 자동으로 읽는 프로젝트 스킬이다. 2026-12-13에 아래 공개 저장소에서 웹 게임 제작에 쓸 만한 것만 골라 복사했다. 엔진 전용(Unity·Godot·Unreal·Roblox) 스킬은 이 프로젝트(HTML5 캔버스)와 맞지 않아 넣지 않았다.

| 출처 (커밋) | 라이선스 | 가져온 스킬 |
| --- | --- | --- |
| gamedev-skills/awesome-gamedev-agent-skills (38c4a02) | Apache-2.0 | game-feel, shader-programming, audio-design, game-ui-ux, performance-optimization, input-systems, procedural-gen, create-game-assets, camera-systems, level-design, physics-tuning, game-ai, save-systems, pixijs-rendering, phaser-core, phaser-arcade-physics, threejs-scene-setup, threejs-materials-lighting, threejs-gltf-loading, prototype-fast, game-jam, itch-publish, puzzle, roguelike |
| majidmanzarpour/threejs-game-skills (def2d5b) | MIT | threejs-game-director, threejs-aaa-graphics-builder, threejs-aaa-vfx-builder, threejs-game-ui-designer, threejs-gameplay-systems, threejs-qa-release, threejs-debug-profiler, threejs-image-generator, threejs-audio-generator, threejs-3d-generator |
| Donchitos/Claude-Code-Game-Studios (abc0de7) | MIT | team-polish, playtest-report, balance-check, brainstorm |
| anthropics/skills (c82f95b) | 각 폴더의 LICENSE.txt | canvas-design, algorithmic-art, webapp-testing, frontend-design |

- 라이선스 원문은 `_licenses/`와 각 스킬 폴더에 있다.
- threejs-image-generator·audio-generator·3d-generator는 각각 Gemini·ElevenLabs·Tripo API 키가 있어야 실제로 생성한다. 키가 없으면 안내만 한다.
- 설치 전 점검: 외부 접속은 위 세 API와 localhost뿐이고, 비밀값을 읽거나 보내는 코드는 없었다.
