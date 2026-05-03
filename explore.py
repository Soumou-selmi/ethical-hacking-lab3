# explore.py
from scapy.all import ARP, Ether, ls

# ls() shows you every available field in a layer and its default value
print("=== ARP fields ===")
ls(ARP())

# Build a forged ARP Reply and inspect it
# op=2 means Reply (op=1 is a Request)
# psrc  = the IP we are pretending to be (the gateway)
# pdst  = who we are lying to (the victim)
# hwdst = the victim's real MAC (so the frame is delivered to them)
# hwsrc is left unset — scapy automatically fills in our own MAC,
#        which is exactly what we want: we claim to BE the gateway
forged = ARP(
    op    = 2,
    psrc  = "192.168.56.1",    # Pretend to be the gateway
    pdst  = "192.168.56.20",   # Lie to the victim
    hwdst = "BB:BB:BB:BB:BB:BB"
)
print("\n=== Forged ARP Reply ===")
forged.show()