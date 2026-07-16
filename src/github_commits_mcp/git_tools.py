"""로컬 git 명령 실행 tool 로직 (status/diff/add/commit/push)."""

from __future__ import annotations

import subprocess


def _run_git(repo_path: str, *args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=repo_path,
        capture_output=True,
        text=True,
        encoding="utf-8",
        stdin=subprocess.DEVNULL,
        timeout=30,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"git {' '.join(args)} 실행 실패")
    return result.stdout.strip()


def git_status(repo_path: str) -> str:
    """로컬 저장소의 변경 파일 목록을 조회한다 (git status --short)."""
    return _run_git(repo_path, "status", "--short") or "변경 사항 없음"


def git_diff(repo_path: str) -> str:
    """로컬 저장소의 변경 내용을 조회한다 (git diff HEAD, staged/unstaged 모두 포함)."""
    return _run_git(repo_path, "diff", "HEAD") or "변경 사항 없음"


def git_add(repo_path: str) -> str:
    """모든 변경사항을 스테이징한다 (git add -A)."""
    _run_git(repo_path, "add", "-A")
    return "스테이징 완료"


def git_commit(repo_path: str, message: str) -> str:
    """스테이징된 변경사항을 커밋한다 (git commit -m)."""
    _run_git(repo_path, "commit", "-m", message)
    return f"커밋 완료: {message}"


def git_push(repo_path: str) -> str:
    """현재 브랜치를 원격 저장소로 push한다."""
    output = _run_git(repo_path, "push")
    return output or "push 완료"
