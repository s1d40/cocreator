def calculate_viral_score(saves: int, shares: int, comments: int, reach: int) -> float:
    if reach == 0:
        return 0.0
    return ((saves * 3) + (shares * 4) + comments) / reach * 100
