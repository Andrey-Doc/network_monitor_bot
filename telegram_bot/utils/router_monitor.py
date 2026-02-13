import asyncio
from typing import List, Dict
from telegram_bot.utils.settings_manager import SettingsManager
from telegram_bot.utils.socket_utils import is_port_open
import os

settings_manager = SettingsManager(base_dir=os.path.abspath(os.path.join(os.path.dirname(__file__), '../../data')))
# Используйте settings_manager.get_setting('...') для получения нужных параметров.

async def check_router_status(ip: str, router_ports: List[int]) -> Dict:
    status = False
    open_ports = []
    for port in router_ports:
        if await is_port_open(ip, port, timeout=2.0):
            status = True
            open_ports.append(port)
    return {
        'ip': ip,
        'status': 'online' if status else 'offline',
        'open_ports': open_ports
    }

async def check_routers_status(ips: List[str], router_ports: List[int]) -> List[Dict]:
    tasks = [check_router_status(ip, router_ports) for ip in ips]
    return await asyncio.gather(*tasks) 
