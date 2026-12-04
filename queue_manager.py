import json
from pathlib import Path

def load_posts(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)

def save_posts(path: Path, posts: list[dict]) -> None:
    with path.open("w", encoding="utf-8") as file:
        json.dump(posts, file, ensure_ascii=False, indent=2)

def update_post_status(path: Path, post_id: str, status: str, error: str | None = None):
    posts = load_posts(path)
    for post in posts:
        if str(post.get("id")) == str(post_id):
            post["status"] = status
            if error:
                post["error"] = error
            break
    save_posts(path, posts)
