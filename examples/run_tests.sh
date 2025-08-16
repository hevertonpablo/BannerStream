#!/bin/bash
# Executa os testes unitários dentro do container API

docker-compose exec api pytest tests/
