from sqlalchemy import func

def norm(expr):
    """Musi odpowiadać wyrażeniu z indeksów w migracji 0018."""
    return func.immutable_unaccent(func.lower(expr))