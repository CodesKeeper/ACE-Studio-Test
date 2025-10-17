import psutil


# 获取ACE Studio的PID
def find_ace_studio_pids():

    ace_pids = []

    # 遍历系统中所有进程
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            # 不区分大小写比较进程名
            if 'ace studio.exe'.lower() == proc.info['name'].lower():
                ace_pids.append(proc.info['pid'])
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            # 忽略无法访问的进程或已结束的进程
            continue

    return ace_pids


def get_ace_studio_pid():
    # 返回第一个找到的PID，未找到则返回None
    pids = find_ace_studio_pids()
    
    return pids[0] if pids else None