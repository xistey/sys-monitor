import os
import time

def get_cpu():
    try:
        with open('/proc/stat') as f:
            cpu = f.readline().strip().split()[1:5]
        total = sum(map(int, cpu))
        idle = int(cpu[3])
        return {'total': total, 'idle': idle}
    except: return None

def get_mem():
    try:
        with open('/proc/meminfo') as f:
            mem = {}
            for line in f:
                if 'MemTotal' in line or 'MemAvailable' in line:
                    k, v = line.split(':')
                    mem[k.strip()] = int(v.strip().split()[0])
        if mem: return mem
    except: pass
    import psutil
    v = psutil.virtual_memory()
    return {'MemTotal': v.total // 1024, 'MemAvailable': v.available // 1024}

def main():
    print("System Monitor (Ctrl+C to stop)")
    cpu1 = get_cpu()
    time.sleep(1)
    try:
        while True:
            cpu2 = get_cpu()
            mem = get_mem()
            if cpu1 and cpu2:
                total_d = cpu2['total'] - cpu1['total']
                idle_d = cpu2['idle'] - cpu1['idle']
                usage = 100 - (idle_d/total_d*100) if total_d else 0
                print(f"CPU: {usage:.1f}%  ", end='')
            if mem:
                used = (mem['MemTotal'] - mem['MemAvailable']) / mem['MemTotal'] * 100
                print(f"RAM: {used:.1f}%")
            cpu1 = cpu2
            time.sleep(2)
    except KeyboardInterrupt: print("\nStopped.")

if __name__ == '__main__': main()