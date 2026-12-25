import json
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

csrf_match = re.search(r"(?:^|;\s*)csrftoken=([^;]+)", COOKIE)
if csrf_match:
    HEADERS["X-CSRFToken"] = csrf_match.group(1)

EXT_MAP = {
    "java": "java",
    "java8": "java",
    "java11": "java",
    "java17": "java",
    "java21": "java",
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

debug_printed = {"list": False, "detail": False}


def get_with_retry(url: str, headers: dict | None = None, max_retries: int = 6) -> requests.Response:
    for attempt in range(1, max_retries + 1):
        resp = session.get(url, headers=headers, timeout=30)
        if resp.status_code != 429:
            return resp
        retry_after = resp.headers.get("Retry-After")
        if retry_after and retry_after.isdigit():
            wait_sec = max(int(retry_after), 5)
        else:
            wait_sec = min(15 * attempt, 90)
        print(f"  [rate-limit] 429 on attempt {attempt}/{max_retries}; sleeping {wait_sec}s...")
        time.sleep(wait_sec)
    return resp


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


def extract_submissions(node) -> list[dict]:
    if isinstance(node, list):
        return [x for x in node if isinstance(x, dict)]

    if isinstance(node, dict):
        priority_keys = (
            "submissions",
            "all_submissions",
            "correct_submissions",
            "user_submissions",
            "results",
            "result",
            "data",
        )
        for key in priority_keys:
            if key in node:
                found = extract_submissions(node[key])
                if found:
                    return found

        for val in node.values():
            if isinstance(val, list) and val and all(isinstance(x, dict) for x in val):
                return val

        if node and all(isinstance(v, dict) for v in node.values()):
            sub_markers = {"lang", "language", "status", "user_score", "sub_id", "submission_id", "marks", "verdict"}
            if any(sub_markers.intersection(v.keys()) for v in node.values()):
                out = []
                for k, v in node.items():
                    item = dict(v)
                    item.setdefault("sub_id", k)
                    out.append(item)
                return out

    return []


def find_first_str(obj, keys: tuple[str, ...]) -> str:
    if isinstance(obj, dict):
        for k in keys:
            val = obj.get(k)
            if isinstance(val, str) and val.strip():
                return val
        for val in obj.values():
            if isinstance(val, (dict, list)):
                found = find_first_str(val, keys)
                if found:
                    return found
    elif isinstance(obj, list):
        for item in obj:
            found = find_first_str(item, keys)
            if found:
                return found
    return ""


def fetch_problem_submissions(slug: str, pid: str) -> list[dict]:
    candidates = []
    if slug:
        candidates.append(f"https://practiceapi.geeksforgeeks.org/api/latest/problems/{slug}/submissions/user/")
    if pid:
        candidates.append(f"https://practiceapi.geeksforgeeks.org/api/latest/problems/{pid}/submissions/user/")

    req_headers = {}
    if slug:
        req_headers["Referer"] = f"https://www.geeksforgeeks.org/problems/{slug}/1"

    last_status = None
    for url in candidates:
        resp = get_with_retry(url, headers=req_headers)
        last_status = resp.status_code
        if resp.status_code == 200:
            data = resp.json()
            subs = extract_submissions(data)
            if subs:
                return subs
            if not debug_printed["list"]:
                debug_printed["list"] = True
                print(f"  [debug] sample submission list payload for {slug or pid}: {json.dumps(data)[:400]}")
            return []
    print(f"  [warn] could not fetch submissions for {slug or pid} (last HTTP {last_status})")
    return []


def is_accepted(sub: dict) -> bool:
    for key in ("is_correct", "accepted", "correct"):
        if key in sub and isinstance(sub[key], bool):
            return sub[key]
    status = str(
        sub.get("status")
        or sub.get("ver
