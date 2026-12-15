# 게임 제작 스킬 모음

이 저장소에서 여는 Claude Code 세션이 자동으로 읽는 프로젝트 스킬이다. 2026-12-13에 아래 공개 저장소에서 웹 게임 제작에 쓸 만한 것만 골라 복사했다. 엔진 전용(Unity·Godot·Unreal·Roblox) 스킬은 이 프로젝트(HTML5 캔버스)와 맞지 않아 넣지 않았다.

| 출처 (커밋) | 라이선스 | 가져온 스킬 |
| --- | --- | --- |
| gamedev-skills/awesome-gamedev-agent-skills (38c4a02) | Apache-2.0 | game-feel, shader-programming, audio-design, game-ui-ux, performance-optimization, input-systems, procedural-gen, create-game-assets, camera-systems, level-design, physics-tuning, game-ai, save-systems, pixijs-rendering, phaser-core, phaser-arcade-physics, threejs-scene-setup, threejs-materials-lighting, threejs-gltf-loading, prototype-fast, game-jam, itch-publish, puzzle, roguelike |
| majidmanzarpour/threejs-game-skills (def2d5b) | MIT | threejs-game-director, threejs-aaa-graphics-builder, threejs-aaa-vfx-builder, threejs-game-ui-designer, threejs-gameplay-systems, threejs-qa-release, threejs-debug-profiler |
| Donchitos/Claude-Code-Game-Studios (abc0de7) | MIT | team-polish, playtest-report, balance-check, brainstorm |
| anthropics/skills (c82f95b) | 각 폴더의 LICENSE.txt | canvas-design, algorithmic-art, webapp-testing, frontend-design |
| gamedev-skills/awesome-gamedev-agent-skills (2026-12-15 추가) | Apache-2.0 | web-game-playtest |
| HKUDS/Game-Anything (2026-12-15 추가) | MIT | ga-audio (SKILL.md와 references/만) |

- 라이선스 원문은 `_licenses/`와 각 스킬 폴더에 있다.
- 유료 API(Gemini·ElevenLabs·Tripo)가 필요한 생성 스킬 3개(threejs-image-generator·audio-generator·3d-generator)는 비용 때문에 뺐다. 그림·소리·음악은 코드로 직접 만든다.
- 설치 전 점검: 남은 스킬의 외부 접속은 localhost뿐이고, 비밀값을 읽거나 보내는 코드는 없었다.
- ga-audio는 Game-Anything 전용 도구(kit·probe·packs·Python 하네스)에 기대는 부분을 빼고 문서만 가져왔다. 본문의 `ga verify`, `ga_harness`, `../ga-game-design` 링크는 이 저장소에서 동작하지 않는다. 쓰는 곳: 믹스 목표(-17 LUFS, -1 dBTP), 이벤트 표, 접근성 점검표.
- web-game-playtest의 `scripts/playtest.mjs`는 Node 내장 모듈과 Playwright만 쓰고 외부로 접속하지 않는다(2026-12-15 확인).
