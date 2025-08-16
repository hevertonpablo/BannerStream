# BannerStream - Objeto de Teste Canônico

Este é o objeto JSON que deve SEMPRE ser utilizado para todos os testes de requisição na pipeline da aplicação BannerStream. Antes de realizar qualquer teste, consulte este documento para garantir que o objeto está correto.

```json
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

**Sempre use este objeto para todos os testes automatizados, manuais ou de integração.**
