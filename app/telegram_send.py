import requests
import os


def build_markdown_caption(product_info: dict, headline: str, description: str) -> str:
    """
    Monta o caption em Markdown para envio no Telegram
    com estilo vitrine (destaques, links, blocos de código).
    """
    product_name = product_info.get("title", "")
    product_price = product_info.get("price", "")
    product_commission = product_info.get("commission", "")
    product_id = product_info.get("id", "")
    product_link = product_info.get("link", "")

    caption = (
        f"📦 *{product_name}*\n\n"
        f"🆔 *ID do Produto:* [{product_id}]({product_link})\n"
        f"💰 *Preço:* {product_price}\n"
        f"📈 *Comissão:* {product_commission}\n"
        f"🔗 *Link de Afiliado:* [Clique aqui]({product_link})\n\n"
        f"🧠 *Headline:*\n```\n{headline}\n```\n\n"
        f"📝 *Descrição:*\n```\n{description}\n```\n\n"
        f"🎬 *Vídeo com Banner:* Assista ao vídeo"
    )
    return caption.strip()


def send_video_to_telegram(bot_token: str, chat_id: str, video_path: str, caption: str = "") -> dict:
    url = f"https://api.telegram.org/bot{bot_token}/sendVideo"
    with open(video_path, "rb") as video_file:
        files = {"video": video_file}
        data = {
            "chat_id": chat_id,
            "caption": caption,
            "parse_mode": "Markdown"  # alterado para Markdown
        }
        response = requests.post(url, data=data, files=files)
    response.raise_for_status()
    return response.json()