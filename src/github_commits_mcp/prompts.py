"""MCP prompt 템플릿 (이슈 생성 안내)."""


def create_issue_prompt(repo: str, title: str, body: str) -> str:
    """배경/작업 내용/기대 결과 형식으로 이슈 본문을 정리해 create_issue tool 호출을 안내한다."""
    return f"""\
다음 정보를 바탕으로 `{repo}` 레포지토리에 이슈를 생성하려고 합니다.

- 제목: {title}
- 초안 본문: {body}

아래 형식으로 본문을 정리한 뒤 create_issue tool을 호출해주세요.

## 배경
(이슈가 필요한 이유, 관련 맥락)

## 작업 내용
(구체적으로 무엇을 할 것인지)

## 기대 결과
(완료 시 어떤 상태가 되어야 하는지)
"""
