from scapy.all import *

arp_table = {}

def detect(packet):

    if packet.haslayer(ARP):

        arp = packet[ARP]

        if arp.op == 2:

            ip = arp.psrc
            mac = arp.hwsrc

            if ip in arp_table:

                if arp_table[ip] != mac:

                    print(f"[ALERTE] {ip} change MAC !")
                    print(f"Ancien : {arp_table[ip]}")
                    print(f"Nouveau : {mac}")

            else:
                arp_table[ip] = mac


sniff(
    filter="arp",
    prn=detect,
    store=False
)