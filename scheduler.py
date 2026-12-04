import logging
from datetime import datetime
from pathlib import Path
from apscheduler.schedulers.blocking import BlockingScheduler
from dotenv import load_dotenv

from publisher import publish_post
from queue_manager import load_posts, save_posts

BASE_DIR = Path(__file__).parent
POSTS_FILE = BASE_DIR / "data" / "posts.json"

def process_due_posts():
    posts = load_posts(POSTS_FILE)
    now = datetime.now().astimezone()
    changed = False

    for post in posts:
        if post.get("status", "pending") != "pending":
            continue
        scheduled = datetime.fromisoformat(post["scheduled_at"])
        if scheduled.tzinfo is None:
            logging.warning("Post %s sem fuso horário; ignorado.", post.get("id"))
            continue
        if scheduled <= now:
            try:
                result = publish_post(post)
                post["status"] = "published"
                post["result"] = result
                post["published_at"] = now.isoformat()
                logging.info("Post %s publicado: %s", post.get("id"), result)
            except Exception as exc:
                post["status"] = "failed"
                post["error"] = str(exc)
                logging.exception("Erro no post %s", post.get("id"))
            changed = True

    if changed:
        save_posts(POSTS_FILE, posts)

def run_scheduler():
    load_dotenv(BASE_DIR / ".env")
    scheduler = BlockingScheduler(timezone="America/Sao_Paulo")
    scheduler.add_job(process_due_posts, "interval", seconds=30, max_instances=1)
    logging.info("Agendador iniciado. Verificando fila a cada 30 segundos.")
    print("Automação ativa. Pressione Ctrl+C para encerrar.")
    process_due_posts()
    scheduler.start()
