# async-soc-alert-pipeline

Pipeline assíncrono simples para ingestão e processamento de alertas de segurança (SOC/SOAR) usando `asyncio` e `aiofiles`.

## O que o projeto faz

- Lê alertas em JSON a partir de `Inputs/alerts.json`
- Enfileira os eventos em uma `asyncio.Queue`
- Processa cada alerta de forma assíncrona
- Gera um arquivo por alerta em `Alerts/`
- Salva saída com `id` (UUID) e `timestamp` UTC

## Estrutura

- `async-alerts-pipeline.py`: script principal
- `Inputs/alerts.json`: arquivo de entrada (lista de alertas)
- `Alerts/`: saída processada (arquivos `Alert_<uuid>.json`)

## Pré-requisitos

- Python 3.11+

## Instalação

```bash
python -m venv .venv
.venv\Scripts\activate
pip install aiofiles
```

## Execução

```bash
python async-alerts-pipeline.py
```

## Formato de entrada

O arquivo `Inputs/alerts.json` deve conter uma lista JSON (`[]`) de objetos.

Exemplo resumido:

```json
[
  {
    "name": "Brute Force VPN",
    "alert_id": "sen-001",
    "severity": "Low",
    "source": "sentinel"
  }
]
```

## Formato de saída

Para cada alerta de entrada, o script cria `Alerts/Alert_<uuid>.json` com estrutura:

```json
{
  "id": "<uuid>",
  "details": { "...": "alerta original" },
  "timestamp": "2026-03-18T18:55:57.005721+00:00"
}
```

## Observações

- Se o arquivo de entrada não existir, estiver vazio ou inválido, nada é processado.
- Apenas itens do tipo objeto JSON (`dict`) são enviados para processamento.
- O diretório `Alerts/` é criado automaticamente, se necessário.
