import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "stats.json"
USER = os.environ.get("GH_USER", "tasedavi-droid")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

QUERY = """
query($login: String!) {
  user(login: $login) {
    name
    login
    createdAt
    followers { totalCount }
    pinnedItems(first: 6, types: REPOSITORY) {
      nodes {
        ... on Repository {
          name
          nameWithOwner
          description
          url
          stargazerCount
          forkCount
          isPrivate
          primaryLanguage { name color }
        }
      }
    }
    repositories(first: 100, privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false) {
      totalCount
      nodes {
        name
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalRepositoriesWithContributedCommits
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def graphql(query: str, variables: dict) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "User-Agent": "profile-readme"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if payload.get("errors"):
        raise RuntimeError(payload["errors"])
    return payload["data"]


def build(user: dict) -> dict:
    langs: dict[str, dict] = {}
    stars = 0
    for repo in user["repositories"]["nodes"]:
        stars += repo["stargazerCount"]
        for edge in repo["languages"]["edges"]:
            item = langs.setdefault(edge["node"]["name"], {"size": 0, "color": edge["node"]["color"]})
            item["size"] += edge["size"]

    cc = user["contributionsCollection"]
    calendar = [
        {"date": d["date"], "count": d["contributionCount"]}
        for w in cc["contributionCalendar"]["weeks"]
        for d in w["contributionDays"]
    ]
    pinned = [p for p in user["pinnedItems"]["nodes"] if p and not p.get("isPrivate")]

    return {
        "updated_at": datetime.now(timezone.utc).isoformat(timespec="minutes"),
        "name": user["name"] or user["login"],
        "login": user["login"],
        "followers": user["followers"]["totalCount"],
        "public_repos": user["repositories"]["totalCount"],
        "stars": stars,
        "commits": cc["totalCommitContributions"],
        "prs": cc["totalPullRequestContributions"],
        "issues": cc["totalIssueContributions"],
        "contributed_repos": cc["totalRepositoriesWithContributedCommits"],
        "total_contributions": cc["contributionCalendar"]["totalContributions"],
        "languages": langs,
        "calendar": calendar,
        "pinned": [
            {
                "name": p["name"],
                "full_name": p["nameWithOwner"],
                "description": p["description"],
                "url": p["url"],
                "stars": p["stargazerCount"],
                "forks": p["forkCount"],
                "language": (p["primaryLanguage"] or {}).get("name"),
                "language_color": (p["primaryLanguage"] or {}).get("color"),
            }
            for p in pinned
        ],
    }


def main() -> int:
    if not TOKEN:
        print("Sem GITHUB_TOKEN: mantendo o cache atual.")
        return 0
    try:
        data = build(graphql(QUERY, {"login": USER})["user"])
    except Exception as exc:
        print(f"Falha ao buscar dados ({exc}); mantendo o cache atual.", file=sys.stderr)
        return 0
    CACHE.parent.mkdir(exist_ok=True)
    CACHE.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print(f"Dados atualizados: {data['total_contributions']} contribuições no último ano.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
