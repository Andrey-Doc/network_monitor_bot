import asyncio
import socket


def is_port_open_sync(ip: str, port: int, timeout: float) -> bool:
    try:
        with socket.create_connection((ip, port), timeout=timeout):
            return True
    except OSError:
        return False


async def is_port_open(ip: str, port: int, timeout: float = 1.5) -> bool:
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        loop = asyncio.get_event_loop()

    try:
        return await loop.run_in_executor(None, is_port_open_sync, ip, port, timeout)
    except Exception:
        return False
