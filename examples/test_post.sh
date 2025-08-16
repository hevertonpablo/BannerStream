#!/bin/bash
# Exemplo de requisição POST para testar o endpoint

curl -X POST http://localhost:8000/process-video/ \
  -H "Content-Type: application/json" \
  -d '{
    "video_url": "https://down-ws-br.vod.susercontent.com/api/v4/11110105/mms/br-11110105-6kfkq-lwooprv6zr06d5.16000081718735709.mp4",
    "headline": "🔥 OFERTA IMPERDÍVEL! 50% OFF",
    "telegram_chat_id": "469969520",
    "product_info": {
      "title": "Conjunto Body Maiô Engana Mamãe com Pareô Saída de Banho Canga de PraiaPlus Size Moda Maior",
      "price": "R$ 199,90",
      "commission": "8,5%"
    }
  }'
