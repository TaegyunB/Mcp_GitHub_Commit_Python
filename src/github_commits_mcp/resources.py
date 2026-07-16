"""MCP resource 콘텐츠 (커밋 메시지 컨벤션 문서)."""

COMMIT_CONVENTION = """\
# 커밋 메시지 컨벤션 (Conventional Commits 기반)

## 형식

```
<type>: <subject>

<body>
```

## type

- feat: 새로운 기능 추가
- fix: 버그 수정
- refactor: 기능 변경 없는 코드 구조 개선
- docs: 문서 수정
- test: 테스트 코드 추가/수정
- chore: 빌드, 설정, 의존성 등 그 외 변경

## 규칙

- subject는 50자 이내, 명령형 현재 시제로 작성한다 (예: "추가한다"가 아닌 "추가").
- subject 끝에 마침표를 붙이지 않는다.
- body가 필요한 경우 subject와 빈 줄로 구분하고, 변경한 이유(why)를 중심으로 작성한다.
- 하나의 커밋은 하나의 논리적 변경만 포함한다.
"""
