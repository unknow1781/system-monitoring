import os
import sys
import socket
from datetime import datetime
import psutil

def clear_screen():
    """ასუფთავებს ტერმინალს Windows-ზე სუფთა ვიზუალისთვის"""
    os.system('cls' if os.name == 'nt' else 'clear')

def get_system_status():
    print("=" * 65)
    print(f"   Windows უსაფრთხოებისა და ქსელის მონიტორი | {datetime.now().strftime('%H:%M:%S')}")
    print("=" * 65)
    
    # 1. სისტემური რესურსების ანალიზი
    cpu_usage = psutil.cpu_percent(interval=0.5)
    memory = psutil.virtual_memory()
    print(f"[📊] CPU დატვირთვა: {cpu_usage}% | ოპერატიული მეხსიერება: {memory.percent}%")
    print("-" * 65)

def monitor_active_connections():
    """ამოწმებს ყველა აქტიურ ქსელურ კავშირს, რომელიც ამჟამად გახსნილია Windows-ში"""
    print("[🌐] აქტიური ქსელური კავშირები (Established Connections):")
    print(f"{'პროგრამა (PID)':<25} {'ლოკალური მისამართი':<22} {'გარე მისამართი':<22}")
    print("-" * 65)
    
    connections = psutil.net_connections(kind='inet')
    count = 0
    
    for conn in connections:
        # გვაინტერესებს მხოლოდ აქტიურად დამყარებული კავშირები
        if conn.status == 'ESTABLISHED':
            l_addr = f"{conn.laddr.ip}:{conn.laddr.port}"
            r_addr = f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else "N/A"
            
            # პროცესის სახელის გაგება PID-ის საშუალებით
            try:
                proc = psutil.Process(conn.pid)
                proc_name = f"{proc.name()} ({conn.pid})"
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                proc_name = f"Unknown ({conn.pid})"
                
            print(f"{proc_name:<25} {l_addr:<22} {r_addr:<22}")
            count += 1
            
    if count == 0:
        print("[*] აქტიური გარე კავშირები ამ მომენტში არ ფიქსირდება.")
    print("-" * 65)

def check_critical_ports():
    """ამოწმებს Windows-ის მნიშვნელოვან პორტებს უსაფრთხოებაზე"""
    critical_ports = {
        135: "RPC (Remote Procedure Call)",
        139: "NetBIOS (File Sharing)",
        445: "SMB (Potential WannaCry Vector)",
        3389: "RDP (Remote Desktop)"
    }
    
    print("[🔒] Windows-ის კრიტიკული პორტების სტატუსი (Localhost Audit):")
    
    for port, name in critical_ports.items():
        # ვცდილობთ ლოკალურად დავუკავშირდეთ პორტს, რათა გავიგოთ გახსნილია თუ არა
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.3)
        result = sock.connect_ex(('127.0.0.1', port))
        
        if result == 0:
            print(f"  ⚠️ პორტი {port:<5} [{name}] -> 🔴 ღიაა (Open) - საჭიროებს კონტროლს!")
        else:
            print(f"  ✔ პორტი {port:<5} [{name}] -> 🟢 დაცულია/დახურულია")
        sock.close()
    print("=" * 65)

def main():
    try:
        while True:
            clear_screen()
            get_system_status()
            monitor_active_connections()
            check_critical_ports()
            
            print("\n[ინსტრუქცია] მონიტორინგი ახლდება ავტომატურად. გასათიშად დააჭირე: Ctrl + C")
            # პროგრამა პაუზდება 5 წამით შემდეგ განახლებამდე
            import time
            time.sleep(5)
            
    except KeyboardInterrupt:
        print("\n[*] მონიტორინგი წარმატებით შეწყდა.")
        sys.exit(0)

if __name__ == "__main__":
    main()