from fastapi import APIRouter
from pydantic import BaseModel
import asyncio

from Persistence_Recovery.aof import AOF
from Basic_Store_FastAPI.app.store import store, lock
from Replication_Client.replica import Replica

router = APIRouter()

aof = AOF()
replica = Replica()


class Item(BaseModel):
    key: str
    value: str


@router.post("/set")
async def set_value(item: Item):
    key = item.key.strip("<>")
    value = item.value.strip("<>")

    async with lock:
        store.set(key, value)
        aof.log_set(key, value)
        replica.replicate(f"SET {key} {value}")

    return {"status": "success"}


@router.get("/get/{key}")
async def get_value(key: str):
    key = key.strip("<>")

    async with lock:
        value = store.get(key)

    return {"value": value}


@router.delete("/delete/{key}")
async def delete_value(key: str):
    key = key.strip("<>")

    async with lock:
        removed = store.delete(key)
        if removed is not None:
            aof.log_delete(key)
            replica.replicate(f"DELETE {key}")

    if removed is None:
        return {"status": "not_found", "key": key}

    return {"status": "deleted", "key": key}


@router.get("/getall")
async def get_all():
    async with lock:
        data = store.items()

    return {"data": data}
