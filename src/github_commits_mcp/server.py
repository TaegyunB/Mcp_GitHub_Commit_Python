"""github-commits-mcp 엔트리포인트. FastMCP + stdio transport."""

from __future__ import annotations

import os

from mcp.server.fastmcp import FastMCP

from . import git_tools, github_tools, prompts, resources

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
GITHUB_USERNAME = os.environ.get("GITHUB_USERNAME", "TaegyunB")

mcp = FastMCP("github-commits-mcp")


def _require_token() -> str:
    if not GITHUB_TOKEN:
        raise RuntimeError("GITHUB_TOKEN 환경변수가 설정되지 않았습니다.")
    return GITHUB_TOKEN


@mcp.tool()
def get_todays_commits() -> str:
    """GitHub 계정이 오늘(한국시간 기준) 올린 모든 레포지토리의 커밋과 각 커밋의 변경 파일 목록을 조회한다."""
    return github_tools.get_todays_commits(_require_token(), GITHUB_USERNAME)


@mcp.tool()
def create_issue(repo: str, title: str, body: str) -> str:
    """지정한 레포지토리(owner/repo)에 제목/본문으로 이슈를 생성한다. 원격 상태를 바꾸는 되돌리기 어려운 작업이므로 실행 전 사용자 확인을 거쳐야 한다."""
    return github_tools.create_issue(_require_token(), repo, title, body)


@mcp.tool()
def git_status(repo_path: str) -> str:
    """로컬 저장소의 변경 파일 목록을 조회한다 (git status --short)."""
    return git_tools.git_status(repo_path)


@mcp.tool()
def git_diff(repo_path: str) -> str:
    """로컬 저장소의 변경 내용을 조회한다 (git diff HEAD, staged/unstaged 모두 포함)."""
    return git_tools.git_diff(repo_path)


@mcp.tool()
def git_add(repo_path: str) -> str:
    """모든 변경사항을 스테이징한다 (git add -A)."""
    return git_tools.git_add(repo_path)


@mcp.tool()
def git_commit(repo_path: str, message: str) -> str:
    """스테이징된 변경사항을 커밋한다 (git commit -m)."""
    return git_tools.git_commit(repo_path, message)


@mcp.tool()
def git_push(repo_path: str) -> str:
    """현재 브랜치를 원격 저장소로 push한다. 되돌리기 어려운 작업이므로 실행 전 사용자 확인을 거쳐야 한다."""
    return git_tools.git_push(repo_path)


@mcp.resource("guide://commit-convention")
def commit_convention() -> str:
    """커밋 메시지 컨벤션 (Conventional Commits 기반). git_diff로 변경 내용을 확인한 뒤 이 문서를 참고해 커밋 메시지를 작성한다."""
    return resources.COMMIT_CONVENTION


@mcp.prompt()
def create_issue_prompt(repo: str, title: str, body: str) -> str:
    """배경/작업 내용/기대 결과 형식으로 이슈 본문을 정리해 create_issue tool 호출을 안내하는 프롬프트."""
    return prompts.create_issue_prompt(repo, title, body)


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
