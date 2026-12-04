import argparse
import logging
from pathlib import Path
from dotenv import load_dotenv

from scheduler import run_scheduler
from publisher import publish_post
from queue_manager import load_posts

BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env")

logging.basicConfig(
    filename=BASE_DIR / "logs" / "automation.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

def main():
    parser = argparse.ArgumentParser(description="Automação simples de publicações sociais")
    parser.add_argument("--once", action="store_true", help="Processa agora os posts pendentes")
    args = parser.parse_args()

    if args.once:
        posts = load_posts(BASE_DIR / "data" / "posts.json")
        for post in posts:
            if post.get("status", "pending") == "pending":
                try:
                    result = publish_post(post)
                    logging.info("Publicado: %s", result)
                except Exception:
                    logging.exception("Falha ao publicar post ID %s", post.get("id"))
        return

    run_scheduler()

if __name__ == "__main__":
    main()
