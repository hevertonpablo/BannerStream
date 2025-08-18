#!/bin/bash
# Testa envio real de vídeo para o Telegram usando cada template
OBJETO_BASE="docs/objeto_teste_canonico.json"
ENDPOINT="http://localhost:8000/process-video/"
TEMPLATES=(headline_banner_template.html headline_template.html headline_text_border_radius_template.html headline_text_box_template.html headline_text_destaque.html template1.html)
for TEMPLATE in "${TEMPLATES[@]}"; do
  echo "Testando envio com template: $TEMPLATE"
  jq --arg t "$TEMPLATE" '.template_name = $t' "$OBJETO_BASE" > /tmp/test_template.json
  curl -i -X POST "$ENDPOINT" \
    -H "Content-Type: application/json" \
    -d @/tmp/test_template.json
  echo "-----------------------------"
done
