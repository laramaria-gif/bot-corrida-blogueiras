import json
import os
import time
from pathlib import Path

import feedparser
import requests
from dotenv import load_dotenv

load_dotenv()
WEBHOOK = os.environ["DISCORD_WEBHOOK_URL"]

YOUTUBE = "https://www.youtube.com/feeds/videos.xml?channel_id="
FEEDS = [
    YOUTUBE + "UCKnMcgDLxDeq9HqUgLhtYbQ",
    YOUTUBE + "UCMpWpGXG8tlWA6Xban2m6oA",
    "https://news.google.com/rss/search?q=%22Corrida+das+Blogueiras%22+when:7d"
    "&hl=pt-BR&gl=BR&ceid=BR:pt-419",
]
TERMO = "corrida das blogueiras"
ARQUIVO = Path("vistos.json")
MAXIMO = 5  # limite de mensagens por execução


def buscar():
    itens = []
    for url in FEEDS:
        try:
            resposta = requests.get(url, timeout=20)
            resposta.raise_for_status()
        except requests.RequestException as erro:
            print(f"Falha em {url}: {erro}")
            continue
        entradas = feedparser.parse(resposta.content).entries
        print(f"{len(entradas)} itens em {url}")
        for e in entradas:
            if TERMO in e.title.lower():
                data = e.get("published_parsed") or time.gmtime(0)
                itens.append((tuple(data), e.id, e.title, e.link))
    return sorted(itens)  # do mais antigo para o mais novo


def salvar(vistos):
    ARQUIVO.write_text(json.dumps(sorted(vistos), indent=2), encoding="utf-8")


def postar(titulo, link):
    if "youtube.com" in link:
        mensagem = {"content": f"🎬 **Vídeo novo sobre a Corrida!**\n{link}"}
    else:
        # o Google Notícias manda o título como "Manchete - Veículo"
        manchete, separador, fonte = titulo.rpartition(" - ")
        if not separador:
            manchete, fonte = titulo, "Google Notícias"
        mensagem = {
            "embeds": [{
                "author": {"name": "👑 Notícia da Corrida das Blogueiras"},
                "title": manchete[:256],
                "url": link,
                "description": f"[Ler a matéria completa]({link})",
                "color": 0xE91E8C,  # rosa
                "footer": {"text": f"Fonte: {fonte}"},
            }]
        }

    mensagem["allowed_mentions"] = {"parse": []}
    try:
        resposta = requests.post(WEBHOOK, json=mensagem, timeout=20)
    except requests.RequestException:
        raise SystemExit("Falha de conexão com o Discord")
    if not resposta.ok:
        raise SystemExit(f"Discord respondeu {resposta.status_code}")

def main():
    primeira_vez = not ARQUIVO.exists()
    vistos = set() if primeira_vez else set(json.loads(ARQUIVO.read_text(encoding="utf-8")))
    novos = [item for item in buscar() if item[1] not in vistos]

    if primeira_vez:
        # evita despejar notícias antigas no canal
        vistos.update(item[1] for item in novos[:-3])
        novos = novos[-3:]

    for _, chave, titulo, link in novos[:MAXIMO]:
        postar(titulo, link)
        vistos.add(chave)
        salvar(vistos)
        time.sleep(2)  # respeita o limite do Discord


if __name__ == "__main__":
    main()