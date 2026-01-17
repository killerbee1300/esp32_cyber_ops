import random

def get_telemetry():
    return {
        "temp": round(20+random.random()*10,2),
        "voltage": round(3.1+random.random()*0.2,2),
        "uptime": random.randint(100,9999)
    }
