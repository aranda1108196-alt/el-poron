import os
import logging
import requests

GRAPH_API_VERSION = os.getenv("GRAPH_API_VERSION", "v22.0")
GRAPH_BASE = f"https://graph.facebook.com/{GRAPH_API_VERSION}"

def publish_post(post: dict) -> dict:
    """
    Publica no Instagram ou Facebook usando a Meta Graph API.
    Instagram: requer conta profissional, permissões e URL pública da imagem.
    Facebook: requer Page ID e token com permissões adequadas.
    """
    platform = post["platform"].lower()
    caption = post.get("caption", "")
    image_url = post.get("image_url")

    if platform == "instagram":
        return _publish_instagram(caption, image_url)
    if platform == "facebook":
        return _publish_facebook(caption, image_url)

    raise ValueError(f"Plataforma não suportada nesta versão: {platform}")

def _publish_instagram(caption: str, image_url: str) -> dict:
    user_id = os.getenv("INSTAGRAM_USER_ID")
    token = os.getenv("META_ACCESS_TOKEN")
    if not user_id or not token:
        raise RuntimeError("Configure INSTAGRAM_USER_ID e META_ACCESS_TOKEN no .env")
    if not image_url:
        raise ValueError("O Instagram exige image_url nesta versão inicial.")
    if not image_url.startswith("https://"):
        raise ValueError("image_url deve ser uma URL HTTPS publicamente acessível.")

    create_url = f"{GRAPH_BASE}/{user_id}/media"
    response = requests.post(create_url, data={
        "image_url": image_url,
        "caption": caption,
        "access_token": token,
    }, timeout=30)
    response.raise_for_status()
    creation_id = response.json()["id"]

    publish_url = f"{GRAPH_BASE}/{user_id}/media_publish"
    response = requests.post(publish_url, data={
        "creation_id": creation_id,
        "access_token": token,
    }, timeout=30)
    response.raise_for_status()
    return {"platform": "instagram", "id": response.json().get("id")}

def _publish_facebook(caption: str, image_url: str | None) -> dict:
    page_id = os.getenv("FACEBOOK_PAGE_ID")
    token = os.getenv("META_ACCESS_TOKEN")
    if not page_id or not token:
        raise RuntimeError("Configure FACEBOOK_PAGE_ID e META_ACCESS_TOKEN no .env")

    if image_url:
        endpoint = f"{GRAPH_BASE}/{page_id}/photos"
        payload = {"url": image_url, "caption": caption, "access_token": token}
    else:
        endpoint = f"{GRAPH_BASE}/{page_id}/feed"
        payload = {"message": caption, "access_token": token}

    response = requests.post(endpoint, data=payload, timeout=30)
    response.raise_for_status()
    return {"platform": "facebook", "id": response.json().get("id")}

