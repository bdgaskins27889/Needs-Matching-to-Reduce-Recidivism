import pandas as pd

def simple_coverage_report(ranked: pd.DataFrame) -> pd.DataFrame:
    """
    How often each service is recommended in top-k.
    """
    return (
        ranked.groupby("service")
        .agg(recommended_count=("id", "count"))
        .sort_values("recommended_count", ascending=False)
        .reset_index()
    )

def subgroup_check(ranked: pd.DataFrame, people: pd.DataFrame, subgroup_col: str = "rural") -> pd.DataFrame:
    """
    High-level equity check: how recommendation distribution differs by subgroup.
    """
    merged = ranked.merge(people[["id", subgroup_col]], on="id", how="left")
    out = (
        merged.groupby([subgroup_col, "service"])
        .size()
        .reset_index(name="count")
    )
    return out

