def median(items):
    if not items:
        return None
    return sorted(items)[len(items) // 2]
