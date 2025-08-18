#!/bin/bash
# Testa todos os templates renderizando vídeos com o objeto canônico

OBJETO="docs/objeto_teste_canonico.json"
ENDPOINT="http://localhost:8000/process-video/"

for TEMPLATE in templates/*.html; do
  echo "Testando template: $TEMPLATE"
  # Copia o nome do template para ser usado pelo backend (ajuste se necessário)
  export TEMPLATE_NAME=$(basename "$TEMPLATE")
  curl -i -X POST "$ENDPOINT" \
    -H "Content-Type: application/json" \
    -d @$OBJETO
  echo "-----------------------------"
done
