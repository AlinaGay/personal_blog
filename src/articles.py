import json
import os
from pathlib import Path

ARTICLES_DIR = Path("data/articles")


def _ensure_dir() -> None:
    ARTICLES_DIR.mkdir(parents=True, exist_ok=True)


def load_all() -> list[dict]:
    """Load all articles from JSON files, sorted by created_at descending."""
    _ensure_dir()
    articles = []
    for filepath in ARTICLES_DIR.glob("*.json"):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                articles.append(json.load(f))
        except (json.JSONDecodeError, OSError):
            continue
    articles.sort(key=lambda a: a.get("created_at", ""), reverse=True)
    return articles


def load_by_slug(slug: str) -> dict | None:
    """Load a single article by slug. Returns None if not found."""
    filepath = ARTICLES_DIR / f"{slug}.json"
    if not filepath.is_file():
        return None
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return None


def save(article: dict) -> None:
    """Save an article to a JSON file named by its slug."""
    _ensure_dir()
    filepath = ARTICLES_DIR / f"{article['slug']}.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(article, f, indent=2, ensure_ascii=False)


def delete(slug: str) -> bool:
    """Delete an article JSON file. Returns True if deleted."""
    filepath = ARTICLES_DIR / f"{slug}.json"
    if filepath.is_file():
        os.remove(filepath)
        return True
    return False


def all_slugs() -> set[str]:
    """Return a set of all existing article slugs."""
    _ensure_dir()
    return {p.stem for p in ARTICLES_DIR.glob("*.json")}
