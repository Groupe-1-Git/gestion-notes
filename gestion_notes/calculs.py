
def calculer_note_minimale(notes):
    if not notes:
        return 0.0
    return float(min(notes))

def calculer_note_maximale(notes):
    if not notes:
        return 0.0
    return float(max(notes))
