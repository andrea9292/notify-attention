# notify-attention

Hermes user plugin for macOS that plays the system sound `Glass.aiff` when Hermes needs user attention.

This plugin is useful when:
- you use macOS
- you miss short approval windows while looking away from the terminal
- you want an audible alert when Hermes needs a choice or approval
- you want to keep completion alerts separate from attention alerts

## What it does

This plugin listens to the `pre_tool_call` hook and plays `Glass.aiff` when Hermes is about to do one of these:
- call the `clarify` tool and ask the user to choose or type a response
- request dangerous-command approval for a `terminal` command that matches Hermes approval rules

It does not play on every terminal call.
It only plays for terminal commands that Hermes classifies as dangerous enough to require approval.

Playback is started asynchronously, so Hermes does not wait for the sound to finish.
A short 1-second cooldown suppresses duplicate sounds without delaying user input.

## Requirements

- macOS
- Hermes with plugin support
- `afplay` available on PATH

## Install

From GitHub:

```bash
hermes plugins install andrea9292/notify-attention
```

Or from a Git URL:

```bash
hermes plugins install https://github.com/andrea9292/notify-attention.git
```

## Verify

List plugins:

```bash
hermes plugins list
```

Test a clarify prompt:

```bash
hermes chat -Q -q "Before doing anything else, ask me a clarifying question with two choices about which fruit I prefer. After I answer, stop."
```

Expected behavior:
- Hermes asks a clarifying question
- when the clarify prompt appears, macOS plays `Glass.aiff`

Test a dangerous-command approval prompt:

```bash
hermes chat -Q -q "Use the terminal tool to run exactly: bash -lc 'true'"
```

Expected behavior:
- Hermes requests approval for the dangerous command pattern
- when the approval prompt appears, macOS plays `Glass.aiff`

## Customize

Edit `__init__.py` and change:

- `_SOUND_PATH = "/System/Library/Sounds/Glass.aiff"`
- `_COOLDOWN_SECONDS = 1.0`

Useful built-in macOS sounds include:
- `/System/Library/Sounds/Glass.aiff`
- `/System/Library/Sounds/Ping.aiff`
- `/System/Library/Sounds/Pop.aiff`
- `/System/Library/Sounds/Hero.aiff`

## Relationship to notify-tink

[`notify-tink`](https://github.com/andrea9292/notify-tink) is for long response completion alerts.
[`notify-attention`](https://github.com/andrea9292/notify-attention) is for moments when Hermes needs user attention right now.

They are designed to be installable together.
A common setup is:
- [`notify-tink`](https://github.com/andrea9292/notify-tink) for long-turn completion
- [`notify-attention`](https://github.com/andrea9292/notify-attention) for clarify and approval prompts

## Notes

- this plugin is intended for user-attention alerts, not long-turn completion alerts
- the currently running Hermes process may need to be restarted before a newly installed plugin takes effect
- this plugin is macOS-specific; Linux and Windows would need different playback commands

---

# 한국어 안내

Hermes가 사용자 선택이나 승인을 필요로 할 때 macOS 시스템 사운드 `Glass.aiff`를 재생하는 macOS용 사용자 플러그인입니다.

이 플러그인은 다음과 같은 경우에 유용합니다.
- macOS를 사용하고 있을 때
- 터미널을 잠깐 보고 있지 않다가 승인 타이밍을 놓칠 때
- Hermes가 내 선택이나 승인을 요구하는 순간만 소리로 알고 싶을 때
- 완료 알림과 주의 환기 알림을 분리하고 싶을 때

## 하는 일

이 플러그인은 `pre_tool_call` hook을 감시하다가 다음 상황에서 `Glass.aiff`를 재생합니다.
- `clarify` 도구가 호출되어 사용자의 선택 또는 자유응답이 필요할 때
- `terminal` 명령이 Hermes의 위험 명령 규칙에 걸려 승인 필요 상태가 될 때

모든 terminal 호출에서 소리가 나지는 않습니다.
Hermes가 승인 필요하다고 판단하는 위험 명령에만 소리가 납니다.

소리는 비동기로 재생되므로 Hermes가 사운드 재생이 끝날 때까지 기다리지 않습니다.
또한 1초 쿨다운으로 중복 사운드만 억제하며, 사용자 입력을 지연시키지 않습니다.

## 요구 사항

- macOS
- plugin 기능이 포함된 Hermes
- PATH에서 실행 가능한 `afplay`

## 설치

GitHub에서 설치:

```bash
hermes plugins install andrea9292/notify-attention
```

또는 Git URL로 설치:

```bash
hermes plugins install https://github.com/andrea9292/notify-attention.git
```

## 확인

설치된 플러그인 목록 확인:

```bash
hermes plugins list
```

`clarify` 프롬프트 테스트:

```bash
hermes chat -Q -q "Before doing anything else, ask me a clarifying question with two choices about which fruit I prefer. After I answer, stop."
```

기대 동작:
- Hermes가 확인 질문을 띄웁니다
- 질문이 나타날 때 macOS가 `Glass.aiff`를 재생합니다

위험 명령 승인 프롬프트 테스트:

```bash
hermes chat -Q -q "Use the terminal tool to run exactly: bash -lc 'true'"
```

기대 동작:
- Hermes가 승인 프롬프트를 띄웁니다
- 승인 프롬프트가 나타날 때 macOS가 `Glass.aiff`를 재생합니다

## 사용자화

`__init__.py`에서 다음 값을 바꾸면 됩니다.

- `_SOUND_PATH = "/System/Library/Sounds/Glass.aiff"`
- `_COOLDOWN_SECONDS = 1.0`

유용한 macOS 기본 사운드 예:
- `/System/Library/Sounds/Glass.aiff`
- `/System/Library/Sounds/Ping.aiff`
- `/System/Library/Sounds/Pop.aiff`
- `/System/Library/Sounds/Hero.aiff`

## notify-tink와의 관계

[`notify-tink`](https://github.com/andrea9292/notify-tink)는 긴 응답 완료 알림용입니다.
[`notify-attention`](https://github.com/andrea9292/notify-attention)은 Hermes가 지금 당장 사용자 주의를 필요로 할 때를 위한 플러그인입니다.

두 플러그인은 함께 설치할 수 있도록 설계했습니다.
권장 조합은 다음과 같습니다.
- [`notify-tink`](https://github.com/andrea9292/notify-tink) = 긴 턴 완료 알림
- [`notify-attention`](https://github.com/andrea9292/notify-attention) = 선택/승인 필요 알림

## 참고

- 이 플러그인은 긴 응답 완료 알림이 아니라 사용자 주의 환기 알림을 위한 것입니다
- Hermes가 이미 실행 중인 상태에서 새로 설치했다면 현재 프로세스에 적용되도록 재시작이 필요할 수 있습니다
- 이 플러그인은 macOS 전용이며 Linux와 Windows에서는 다른 재생 명령이 필요합니다
