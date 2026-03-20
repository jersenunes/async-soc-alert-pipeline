import aiofiles
import asyncio
import datetime
import json
import uuid
from pathlib import Path
from typing import Dict, List


async def read_a_json_file(path: Path) -> List:
    try:
        async with aiofiles.open(path, 'r', encoding='utf-8') as file:
            content = await file.read()

        if not content.strip():
            return []

        return json.loads(content)
    
    except FileNotFoundError:
        print(f"File not found: {path}")
        return []
    
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON from {path}: {e}")
        return []
    

async def ingest_alerts(alerts_path: Path, alerts_queue: asyncio.Queue):
    alerts = await read_a_json_file(alerts_path)

    if not alerts:
        print(f"No alerts found in: {alerts_path}")
        await alerts_queue.put(None)
        return
    
    if not isinstance(alerts, list):
        print(f"Expected a list of alerts in: {alerts_path}")
        await alerts_queue.put(None)
        return
    
    for alert in alerts:
        if isinstance(alert, dict):
            await alerts_queue.put(alert)
    
    await alerts_queue.put(None)


async def process_alerts(alerts_queue: asyncio.Queue, path: Path, lock: asyncio.Lock):
    while True:
        try:
            alert = await alerts_queue.get()
            
            if alert is None:
                break

            id_value = str(uuid.uuid4())

            alert_payload = {
                "id": id_value,
                "details": alert,
                "timestamp": datetime.datetime.now(datetime.UTC).isoformat()
            }

            file_path  = path / f'Alert_{id_value}.json'

            await save_alert(path=file_path, alert=alert_payload, lock=lock)
            
        finally:
            alerts_queue.task_done()


async def save_alert(path: str | Path, alert: Dict, lock: asyncio.Lock):
    async with lock:
        async with aiofiles.open(path, 'w') as file:
            await file.write(json.dumps(alert, ensure_ascii=False, indent=2))


async def main():
    root_folder = Path(__file__).parent
    alerts_folder = root_folder / 'Alerts'
    inputs_folder= root_folder / 'Inputs' / 'alerts.json'

    alerts_folder.mkdir(parents=True, exist_ok=True)

    file_lock = asyncio.Lock()
    alerts_queue = asyncio.Queue()

    task_ingest = asyncio.create_task(
        ingest_alerts(alerts_path=inputs_folder, alerts_queue=alerts_queue)
    )
    task_process = asyncio.create_task(
        process_alerts(alerts_queue=alerts_queue, path=alerts_folder, lock=file_lock)
    )

    await task_ingest
    await alerts_queue.join()
    await task_process


if __name__ == '__main__':
    asyncio.run(main())
