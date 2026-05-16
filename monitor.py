import psutil
import time

def get_cpu():
    return psutil.cpu_percent(interval=1)

def get_memory():
    memory = psutil.virtual_memory()
    return memory.percent

def get_disk():
    disk = psutil.disk_usage('/')
    return disk.percent

def monitor():
    while True:
        print("\n--- Server Health ---")
        print(f"CPU Usage: {get_cpu()}%")
        print(f"Memory Usage: {get_memory()}%")
        print(f"Disk Usage: {get_disk()}%")
        time.sleep(5)

if __name__ == "__main__":
    monitor()