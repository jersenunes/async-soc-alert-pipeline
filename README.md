# async-soc-alert-pipeline

A simple asynchronous pipeline for ingesting and processing security alerts (SOC/SOAR style) using `asyncio` and `aiofiles`.

## What This Project Does

- Reads JSON alerts from `Inputs/alerts.json`
- Queues events in an `asyncio.Queue`
- Processes each alert asynchronously
- Generates one output file per alert in `Alerts/`
- Stores output with `id` (UUID) and UTC `timestamp`

## Project Structure

- `async-alerts-pipeline.py`: main script
- `Inputs/alerts.json`: input file (list of alerts)
- `Alerts/`: processed output (`Alert_<uuid>.json` files)

## Requirements

- Python 3.11+

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install aiofiles
```

## Run

```bash
python async-alerts-pipeline.py
```

## Input Format

`Inputs/alerts.json` must contain a JSON list (`[]`) of objects.

Short example:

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

## Output Format

For each input alert, the script creates `Alerts/Alert_<uuid>.json` with this structure:

```json
{
  "id": "<uuid>",
  "details": { "...": "original alert" },
  "timestamp": "2026-03-18T18:55:57.005721+00:00"
}
```

## Notes

- If the input file is missing, empty, or invalid, nothing is processed.
- Only JSON object items (`dict`) are sent to processing.
- The `Alerts/` directory is created automatically when needed.
