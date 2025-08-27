def check_overlap(start1, end1, start2, end2):
    return start1 < end2 and start2 < end1

def validate_utc(timestamp):
    from datetime import datetime
    try:
        datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False