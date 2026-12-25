
import os
import re
import time
from pathlib import Path
import requests

HANDLE = os.environ.get("GFG_HANDLE", "athv").strip()
COOKIE = os.environ.get("GFG_COOKIE", "").strip()

if not COOKIE:
    raise SystemExit("ERROR: GFG_COOKIE environment variable is missing.")

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
    "Origin": "https://www.geeksforgeeks.org",
    "Referer": "https://www.geeksforgeeks.org/",
    "Cookie": COOKIE,
}

EXT_MAP = {
    "java": "java",
    "java8": "java",
    "java11": "java",
    "java17": "java",
    "cpp": "cpp",
    "cpp14": "cpp",
    "cpp17": "cpp",
    "cpp20": "cpp",
    "c++": "cpp",
    "c": "c",
    "python": "py",
    "python3": "py",
    "py": "py",
    "javascript": "js",
    "js": "js",
    "node": "js",
    "csharp": "cs",
    "c#": "cs",
    "go": "go",
    "golang": "go",
    "kotlin": "kt",
    "rust": "rs",
    "sql": "sql",
}

session = requests.Session()
session.headers.update(HEADERS)


def get_ext(lang: str) -> str:
    key = re.sub(r"[^a-z0-9+#]", "", (lang or "").lower())
    return EXT_MAP.get(key, "txt")


def fetch_solved_problems() -> list[dict]:
    url = "https://practiceapi.geeksforgeeks.org/api/v1/user/problems/submissions/"
    payload = {"handle": HANDLE, "requestType": "", "year": "", "month": ""}
    resp = session.post(url, json=payload, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    buckets = data.get("result") or data.get("solvedStats") or {}
    if not isinstance(buckets, dict):
        raise RuntimeError(f"Unexpected solved-problems payload keys: {list(data.keys())}")

    problems = []
    for difficulty, items in buckets.items():
        diff_name = str(difficulty).strip().title()
        if isinstance(items, dict):
            # Format: {"12345": {"pname": "...", "slug": "..."}} or {"questions": [...]}
            if "questions" in items and isinstance(items["questions"], list):
                for item in items["questions"]:
                    problems.append({
                        "difficulty": diff_name,
                        "id": str(item.get("id") or item.get("problem_id") or ""),
                        "name": item.get("pname") or item.get("question") or item.get("slug", ""),
                        "slug": item.get("slug") or "",
                    })
            else:
                for pid, item in items.items():
                    if not isinstance(item, dict):
                        continue
                    problems.append({
                        "difficulty": diff_name,
                        "id": str(pid),
                        "name": item.get("pname") or item.get("question") or item.get("slug", str(pid)),
                        "slug": item.get("slug") or "",
                    })
        elif isinstance(items, list):
            for item in items:
                if not isinstance(item, dict):
                    continue
                problems.append({
                    "difficulty": diff_name,
                    "id": str(item.get("id") or item.get("problem_id") or ""),
                    "name": item.get("pname") or item.get("question") or item.get("slug", ""),
                    "slug": item.get("slug") or "",
                })
    return problems


def fetch_problem_submissions(slug: str, pid: str) -> list[dict]:
    candidates = []
    if slug:
        candidates.append(f"https://practiceapi.geeksforgeeks.org/api/latest/problems/{slug}/submissions/user/")
    if pid:
        candidates.append(f"https://practiceapi.geeksforgeeks.org/api/latest/problems/{pid}/submissions/user/")

    last_status = None
    for url in candidates:
        resp = session.get(url, timeout=30)
        last_status = resp.status_code
        if resp.status_code == 200:
            data = resp.json()
            if isinstance(data, list):
                return data
            if isinstance(data, dict):
                for key in ("results", "submissions", "data", "result"):
                    val = data.get(key)
                    if isinstance(val, list):
                        return val
                print(f"  [debug] unexpected submission list keys for {slug or pid}: {list(data.keys())}")
                return []
    print(f"  [warn] could not fetch submissions for {slug or pid} (last HTTP {last_status})")
    return []


def is_accepted(sub: dict) -> bool:
    for key in ("is_correct", "accepted"):
        if key in sub and isinstance(sub[key], bool):
            return sub[key]
    status = str(sub.get("status") or sub.get("verdict") or sub.get("result") or "").strip().lower()
    if status in {"correct", "accepted", "ac", "1", "true", "passed"}:
        return True
    if sub.get("user_score") and float(sub["user_score"]) > 0:
        return True
    return False


def pick_best_submission(subs: list[dict]) -> dict | None:
    if not subs:
        return None
    accepted = [s for s in subs if is_accepted(s)]
    return accepted[0] if accepted else subs[0]


def fetch_submission_detail(sub_id: str) -> dict:
    url = f"https://practiceapi.geeksforgeeks.org/api/latest/problems/submissions/{sub_id}/"
    resp = session.get(url, timeout=30)
    resp.raise_for_status()
    return resp.json()


def safe_slug(text: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "-", text.strip()).strip("-")
    return cleaned or "problem"


def main() -> None:
    problems = fetch_solved_problems()
    print(f"Found {len(problems)} solved problems for handle '{HANDLE}'.")
    saved = 0

    for idx, prob in enumerate(problems, 1):
        slug = prob["slug"]
        pid = prob["id"]
        name = prob["name"]
        difficulty = prob["difficulty"] or "Unsorted"
        print(f"[{idx}/{len(problems)}] {difficulty} / {name} ({slug or pid})")

        subs = fetch_problem_submissions(slug, pid)
        best = pick_best_submission(subs)
        if not best:
            print("  -> no submissions returned; skipping")
            continue

        sub_id = str(best.get("sub_id") or best.get("submission_id") or best.get("id") or "").strip()
        if not sub_id:
            print(f"  -> missing submission id; keys={list(best.keys())}")
            continue

        detail = fetch_submission_detail(sub_id)
        code = (
            detail.get("user_code")
            or detail.get("code")
            or detail.get("source_code")
            or detail.get("submission_code")
            or ""
        )
        lang = (
            detail.get("lang")
            or detail.get("language")
            or best.get("lang")
            or best.get("language")
            or ""
        )

        if not code.strip():
            print(f"  -> empty code in submission {sub_id}; keys={list(detail.keys())}")
            continue

        ext = get_ext(lang)
        folder = Path(difficulty) / safe_slug(slug or name)
        folder.mkdir(parents=True, exist_ok=True)

        code_file = folder / f"{safe_slug(slug or name)}.{ext}"
        code_file.write_text(code.rstrip() + "\n", encoding="utf-8")

        problem_url = f"https://www.geeksforgeeks.org/problems/{slug}/1" if slug else "https://www.geeksforgeeks.org/"
        readme_file = folder / "README.md"
        readme_file.write_text(
            f"# {name}\n\n"
            f"- **Difficulty:** {difficulty}\n"
            f"- **Language:** {lang or ext}\n"
            f"- **Problem Link:** [{name}]({problem_url})\n",
            encoding="utf-8",
        )
        saved += 1
        time.sleep(0.4)

    print(f"\nDone. Synced {saved}/{len(problems)} solutions.")


if __name__ == "__main__":
    main()
