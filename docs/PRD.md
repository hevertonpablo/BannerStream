# Product Requirements Document (PRD)

## Objetivo
Desenvolver uma aplicação Python para manipulação de vídeos, renderizar headlines e enviar o resultado via Telegram.

## Funcionalidades
 - Receber requisições HTTP com dados do vídeo, headline e produto
 - Baixar vídeo
 - Renderizar template HTML como imagem transparente
 - Sobrepor imagem ao vídeo
 - Enviar vídeo final ao bot do Telegram
 - Sistema de filas para download, manipulação e envio
 - Configuração de duração da headline e template
 - Documentação Swagger/OpenAPI
 - Testes unitários e ponta a ponta

## Observação sobre integração com Telegram

Esta aplicação **não recebe comandos nem requisições do bot do Telegram**. O fluxo é unidirecional: apenas envia vídeos para o bot, que por sua vez entrega ao usuário final. Não há integração de webhooks ou tratamento de comandos do bot.

## Requisitos Técnicos
- Python, Docker, Celery, Redis, FastAPI, MoviePy, Selenium, Pillow, WeasyPrint, python-telegram-bot
- Clean Code e Clean Architecture
- Testes em `tests/` e `examples/`
- Documentação em `docs/`

## Recursos da VPS
- 4 vCPUs, 16 GB RAM, 200 GB NVMe SSD, 16 TB banda

## Observações
- Suporte a múltiplas requisições simultâneas
- Imagens com transparência
- Validação de regressões
