# notify-attention installed

This plugin plays macOS `Glass.aiff` when Hermes needs user attention:
- a `clarify` prompt
- a dangerous-command approval prompt

Quick tests:

```bash
hermes chat -Q -q "Before doing anything else, ask me a clarifying question with two choices about which fruit I prefer. After I answer, stop."
```

```bash
hermes chat -Q -q "Use the terminal tool to run exactly: bash -lc 'true'"
```

If you installed the plugin while Hermes was already running, restart Hermes first so the current process reloads plugins.

---

한국어 안내:
이 플러그인은 Hermes가 사용자 선택이나 승인을 필요로 할 때 macOS `Glass.aiff`를 재생합니다.
- `clarify` 질문
- 위험 명령 승인 프롬프트

설치 후 바로 동작하지 않으면 Hermes를 재시작한 뒤 다시 테스트해 주세요.
