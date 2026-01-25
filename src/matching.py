import numpy as np
import pandas as pd

def score_service_fit(people: pd.DataFrame, service_catalog: pd.DataFrame) -> pd.DataFrame:
    """
    Transparent, rule-informed scoring baseline:
    score = % of target needs present + small penalty for known barriers.
    Returns long-form scores: (id, service, score).
    """
    barrier_cols = [c for c in people.columns if c.startswith("barrier_")]

    scores = []
    for _, svc in service_catalog.iterrows():
        targets = svc["targets"]
        # fraction of targeted needs present
        target_score = people[targets].mean(axis=1) if len(targets) else 0.0
        barrier_penalty = people[barrier_cols].mean(axis=1) * 0.10 if barrier_cols else 0.0
        score = (target_score - barrier_penalty).clip(lower=0)

        scores.append(pd.DataFrame({
            "id": people["id"].values,
            "service": svc["service"],
            "score": score.values
        }))

    return pd.concat(scores, ignore_index=True)


def rank_services(scores_long: pd.DataFrame, top_k: int = 3) -> pd.DataFrame:
    """
    Return top-k services per person with scores.
    """
    ranked = (
        scores_long.sort_values(["id", "score"], ascending=[True, False])
        .groupby("id")
        .head(top_k)
        .reset_index(drop=True)
    )
    ranked["rank"] = ranked.groupby("id").cumcount() + 1
    return ranked

