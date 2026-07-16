"""GitHub API 연동 tool 로직 (오늘 커밋 조회, 이슈 생성)."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import httpx

GITHUB_API = "https://api.github.com"
KST = timezone(timedelta(hours=9))


def _headers(token: str) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


def _todays_kst_range() -> tuple[str, str]:
    now_kst = datetime.now(KST)
    start = now_kst.replace(hour=0, minute=0, second=0, microsecond=0)
    end = now_kst.replace(hour=23, minute=59, second=59, microsecond=0)
    return start.isoformat(), end.isoformat()


def get_todays_commits(token: str, username: str) -> str:
    """오늘(KST) 자정~자정 범위로 지정 계정이 올린 모든 레포지토리의 커밋과 변경 파일 목록을 조회한다."""
    start_iso, end_iso = _todays_kst_range()
    query = f"author:{username} committer-date:{start_iso}..{end_iso}"

    with httpx.Client(headers=_headers(token), timeout=30.0) as client:
        search_resp = client.get(
            f"{GITHUB_API}/search/commits",
            params={"q": query, "sort": "committer-date", "order": "asc", "per_page": 100},
        )
        search_resp.raise_for_status()
        items = search_resp.json().get("items", [])

        if not items:
            return "오늘 올린 커밋이 없습니다."

        lines: list[str] = [f"오늘({start_iso[:10]}, KST) 커밋 {len(items)}건\n"]
        for item in items:
            repo_full_name = item["repository"]["full_name"]
            sha = item["sha"]
            message = item["commit"]["message"].splitlines()[0]

            detail_resp = client.get(f"{GITHUB_API}/repos/{repo_full_name}/commits/{sha}")
            detail_resp.raise_for_status()
            files = detail_resp.json().get("files", [])
            file_lines = "\n".join(f"    - {f['filename']} ({f['status']})" for f in files) or "    - (변경 파일 없음)"

            lines.append(f"- [{repo_full_name}] {sha[:7]} {message}\n{file_lines}")

        return "\n".join(lines)


def create_issue(token: str, repo: str, title: str, body: str) -> str:
    """지정한 레포지토리(owner/repo)에 제목/본문으로 이슈를 생성한다."""
    with httpx.Client(headers=_headers(token), timeout=30.0) as client:
        resp = client.post(
            f"{GITHUB_API}/repos/{repo}/issues",
            json={"title": title, "body": body},
        )
        resp.raise_for_status()
        data = resp.json()
        return f"이슈 생성 완료: {data['html_url']}"
