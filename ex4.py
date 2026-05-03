from scapy.all import *

arp = ARP(op=1, pdst="192.168.56.20")

frame = Ether(dst="ff:ff:ff:ff:ff:ff") / arp

print(frame.summary())

frame.show()

hexdump(frame)