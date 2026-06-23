# Placeholder scoring functions — keep modular and configurable.
# DO NOT finalize business logic here. Replace / extend in production.

from typing import List, Dict, Any


def distance_to_score(distance: float) -> float:
    # simple placeholder: convert distance (smaller=closer) to score
    # NOTE: This is intentionally trivial. Replace with production formula.
    return max(0.0, 1.0 - float(distance))


def rank_results(results: List[Dict[str, Any]], query_embedding=None) -> List[Dict[str, Any]]:
    ranked = []
    for r in results:
        score = distance_to_score(r.get("distance", 1.0))
        ranked.append({
            "id": r.get("id"),
            "score": score,
            "metadata": r.get("metadata"),
        })
    # sort descending by score
    ranked.sort(key=lambda x: x["score"], reverse=True)
    return ranked
