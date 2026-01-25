import numpy as np
import pandas as pd

def make_synthetic_people(n: int = 800, seed: int = 42) -> pd.DataFrame:
    """
    Create synthetic reentry profiles (NO PII) with needs indicators.
    This mirrors common needs assessment domains.
    """
    rng = np.random.default_rng(seed)

    df = pd.DataFrame({
        "id": np.arange(1, n + 1),
        "needs_employment": rng.integers(0, 2, n),
        "needs_housing": rng.integers(0, 2, n),
        "needs_transport": rng.integers(0, 2, n),
        "needs_mh": rng.integers(0, 2, n),
        "needs_sud": rng.integers(0, 2, n),
        "needs_documents": rng.integers(0, 2, n),
        "barrier_childcare": rng.integers(0, 2, n),
        "barrier_no_id": rng.integers(0, 2, n),
        "rural": rng.integers(0, 2, n),
    })

    # A synthetic "outcome" for training a baseline service-fit model.
    # IMPORTANT: This is not recidivism. It's a proxy for service engagement / fit.
    # You will replace this with real fit/outcomes in SVORI mode.
    df["engaged_in_services_90d"] = (
        0.25
        + 0.20 * df["needs_housing"]
        + 0.15 * df["needs_sud"]
        + 0.10 * df["needs_employment"]
        - 0.10 * df["barrier_no_id"]
        - 0.08 * df["needs_transport"]
        + rng.normal(0, 0.10, n)
    )
    df["engaged_in_services_90d"] = (df["engaged_in_services_90d"] > 0.35).astype(int)

    return df


def make_synthetic_services(seed: int = 42) -> pd.DataFrame:
    """
    A minimal, realistic service catalog. In real-world deployments,
    replace/extend this with program inventory data.
    """
    services = [
        ("housing_navigation", ["needs_housing", "needs_documents"]),
        ("employment_training", ["needs_employment", "needs_documents"]),
        ("mental_health_care", ["needs_mh", "needs_transport"]),
        ("sud_treatment", ["needs_sud", "needs_transport"]),
        ("transport_support", ["needs_transport"]),
        ("id_document_help", ["needs_documents", "barrier_no_id"]),
    ]
    rows = []
    for s, feats in services:
        rows.append({"service": s, "targets": feats})
    return pd.DataFrame(rows)

