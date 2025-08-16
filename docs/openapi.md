# Documentação Swagger/OpenAPI

Acesse a documentação interativa dos endpoints em:

- [http://localhost:8000/docs](http://localhost:8000/docs)
- [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Endpoint principal

### POST /process-video/
Recebe requisição JSON para processamento de vídeo e envio via Telegram.

#### Exemplo de payload:
```
{
  "video_url": "https://down-ws-br.vod.susercontent.com/api/v4/11110105/mms/br-11110105-6kfkq-lwooprv6zr06d5.16000081718735709.mp4",
  "headline": "🔥 OFERTA IMPERDÍVEL! 50% OFF",
  "telegram_chat_id": "469969520",
  "product_info": {
    "title": "Conjunto Body Maiô Engana Mamãe com Pareô Saída de Banho Canga de PraiaPlus Size Moda Maior",
    "price": "R$ 199,90",
    "commission": "8,5%"
  }
}
```

#### Resposta:
- `task_id`: ID da task Celery
- `status`: "queued"

## Observações
 - O processamento é assíncrono e o vídeo será enviado ao bot do Telegram após finalização.
 - A aplicação não recebe comandos nem requisições do bot do Telegram, apenas envia vídeos.
 - Consulte o status da task via Celery (implementar endpoint de consulta futuramente).
