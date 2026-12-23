## Bot de notícias da Corrida das Blogueiras

Publica automaticamente em um canal do Discord os vídeos e as notícias sobre a Corrida das Blogueiras. Para conseguir estudar, desinstalei redes sociais como TikTok e Instagram e parei de passar tempo no Google e no YouTube. Como estou sempre no Discord, criei este bot para acompanhar as notícias de um jeito mais fácil, sem cair nas distrações. É uma solução para um problema do meu dia a dia.

## Como funciona
O GitHub Actions executa o script a cada 15 minutos, aproximadamente.
O script lê os feeds RSS do YouTube (DiaTV e Diva Depressão) e do Google Notícias.
Os itens novos são enviados ao canal por um webhook do Discord.
O arquivo vistos.json guarda o que já foi enviado, para não repetir.

## Tecnologias
Python · requests · feedparser · python-dotenv · webhook do Discord · GitHub Actions

## Como usar no seu servidor
Faça um Fork deste repositório.
No seu fork, apague o arquivo vistos.json.
No Discord, abra as configurações do canal e vá em Integrações > Webhooks. Crie um webhook e copie a URL.
No GitHub, vá em Settings > Secrets and variables > Actions e crie o secret DISCORD_WEBHOOK_URL com essa URL.
Na aba Actions, ative os workflows, abra bot-noticias, habilite o agendamento se ele estiver desativado e clique em Run workflow.

## Rodar no computador (Windows)
```bash
git clone https://github.com/laramaria-gif/bot-corrida-blogueiras.git
cd bot-corrida-blogueiras
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```
Crie um arquivo .env:
```
DISCORD_WEBHOOK_URL=sua_url_aqui
```
Depois, execute python bot.py.

> Nunca publique a URL do webhook: quem a tiver consegue postar no canal.

## Print: Mensagens do Bot
<img width="1245" height="938" alt="image" src="https://github.com/user-attachments/assets/3e85143b-dce1-4ede-8076-f014811d6c44" />


## Autora
Lara Maria · @laramaria-gif
