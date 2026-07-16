"""stdio transport로 뜬 github-commits-mcp 서버에 실제로 접속해 목록을 조회하는 스모크 테스트."""

import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> None:
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "github_commits_mcp.server"],
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("TOOLS:", [t.name for t in tools.tools], flush=True)

            resources = await session.list_resources()
            print("RESOURCES:", [str(r.uri) for r in resources.resources], flush=True)

            prompts = await session.list_prompts()
            print("PROMPTS:", [p.name for p in prompts.prompts], flush=True)

            resource_content = await session.read_resource("guide://commit-convention")
            print("RESOURCE CONTENT OK:", len(resource_content.contents[0].text) > 0, flush=True)

            status_result = await session.call_tool("git_status", {"repo_path": "."})
            print(
                "GIT_STATUS (isError=%s):" % status_result.isError,
                status_result.content[0].text[:120],
                flush=True,
            )


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(main(), timeout=20))
