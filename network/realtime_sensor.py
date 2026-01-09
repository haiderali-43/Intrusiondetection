from scapy.all import sniff, IP, TCP, UDP, ICMP
import time, requests

API = "http://127.0.0.1:8000/predict"

def service_from_port(port):
    return {80:"http", 443:"https", 53:"dns"}.get(port, "-")

def handle_packet(pkt):
    if IP not in pkt:
        return

    proto = "icmp" if ICMP in pkt else "tcp" if TCP in pkt else "udp"

    payload = {
        "data": {
            "dur": round(time.time() % 2, 2),
            "proto": proto,
            "service": service_from_port(pkt[TCP].dport) if TCP in pkt else "-",
            "state": "CON",
            "spkts": 1,
            "dpkts": 0,
            "sbytes": len(pkt),
            "dbytes": 0
        }
    }

    try:
        requests.post(API, json=payload, timeout=0.5)
    except:
        pass

print("📡 Live packet capture started...")
sniff(prn=handle_packet, store=False)
