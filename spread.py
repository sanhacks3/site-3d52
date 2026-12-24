def spread(items):
    if not items:
        return None
    return max(items) - min(items)
