def analyze(report):
    summary = f"""
Firmware: {report['name']}
Capabilities: {", ".join(report['caps'])}
Risk Areas: API exposure, OTA handling, GPIO misuse
Recommendation: Add auth, encrypt comms, validate updates.
"""
    return summary
