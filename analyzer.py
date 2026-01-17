import os, re, hashlib

def analyze_bin(path):
    with open(path,"rb") as f:
        data = f.read()

    strings = re.findall(b"[ -~]{4,}", data)
    decoded = [s.decode(errors="ignore") for s in strings]

    caps = []
    for s in decoded:
        ls = s.lower()
        if any(x in ls for x in ["gpio","pin"]): caps.append("GPIO")
        if "relay" in ls: caps.append("RELAY")
        if "sensor" in ls: caps.append("SENSOR")
        if "ota" in ls: caps.append("OTA")
        if "wifi" in ls: caps.append("WIFI")
        if "http" in ls: caps.append("HTTP")

    return {
        "name": os.path.basename(path),
        "size": os.path.getsize(path),
        "hash": hashlib.sha256(data).hexdigest(),
        "strings": decoded[:100],
        "caps": sorted(set(caps)),
        "commands": [s for s in decoded if len(s)<30][:20]
    }
