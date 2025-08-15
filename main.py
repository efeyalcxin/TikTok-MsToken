import time
from concurrent.futures import ThreadPoolExecutor
from f2.apps.tiktok.utils import TokenManager
import threading

NUM_THREADS = 500 # THREADS = 1 MSTOKEN / 5 SECONDS
INTERVAL = 1  # SECONDS BETWEEN GENERATIONS
STOP_EVENT = threading.Event()
FILE_LOCK = threading.Lock()

def generate_mstoken():
    """Saves inside file"""
    token = TokenManager.gen_real_msToken()
    if token:
        with FILE_LOCK:
            with open("mstoken.txt", "a", encoding="utf-8") as f:
                f.write(f"{token}\n")

def run_threads():
    with ThreadPoolExecutor(max_workers=NUM_THREADS) as executor:
        while not STOP_EVENT.is_set():
            futures = [executor.submit(generate_mstoken) for _ in range(NUM_THREADS)]
            for f in futures:
                f.result()
            time.sleep(INTERVAL)

if __name__ == "__main__":
    try:
        run_threads()
    except KeyboardInterrupt:
        STOP_EVENT.set()
