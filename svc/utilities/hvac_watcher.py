import threading
import time

from svc.constants.home_automation import Hvac
from svc.services import thermostat_service


def start_hvac_watcher():
    thread = threading.Thread(target=_watch_hvac, daemon=True)
    thread.start()


def _watch_hvac():
    __stop_hvac_safely()
    while True:
        try:
            thermostat_service.run_thermostat()
        except Exception:
            __stop_hvac_safely()
        time.sleep(Hvac.WATCH_INTERVAL_SECONDS)


def __stop_hvac_safely():
    try:
        thermostat_service.stop_hvac()
    except Exception:
        pass
