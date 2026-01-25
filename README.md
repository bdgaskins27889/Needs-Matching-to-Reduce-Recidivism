# Needs‑Matching to Reduce Recidivism

**A data‑driven matching framework that connects returning citizens to the *right* supports at the *right* time—reducing churn, disengagement, and avoidable re‑incarceration.**

---

## Why This Exists

Reentry fails most often not because services don’t exist—but because **people are mismatched to them**.

Returning citizens face overlapping needs (employment, housing, mental health care, substance use treatment, transportation, documentation). When services are assigned without structure, individuals cycle through programs that don’t fit, disengage, or fall through gaps.

This project reframes reentry from *one‑size‑fits‑all* to **needs‑aware matching**, using data to support **better sequencing and prioritization of services**.

This is a **decision‑support system**, not a risk score.

---

## What the System Does

* **Input:** Individual‑level (or aggregated) needs indicators and contextual constraints
* **Process:** Interpretable models that rank or recommend services based on fit
* **Output:** A prioritized list of services or supports per profile
* **Use Case:** Case management support, program design, and reentry planning

### Intended Users

* Reentry service providers
* Case managers and program coordinators
* Workforce development agencies
* Researchers studying recidivism reduction

---

## Matching Framing (Important)

This project treats matching as a **ranking and recommendation problem**, not a prediction of criminal behavior.

The goal is to answer:

> *“Given a person’s needs and constraints, which services are most likely to support stability right now?”*

This avoids labeling individuals as “high‑risk” and instead focuses on **fit, timing, and access**.

---

## 60‑Second Demo

```bash
git clone https://github.com/bdgaskins27889/Needs-Matching-to-Reduce-Recidivism.git
cd Needs-Matching-to-Reduce-Recidivism
pip install -r requirements.txt
jupyter notebook
```

Open:

* `notebooks/baseline_matching_model.ipynb`

This notebook demonstrates:

* Feature construction from needs indicators
* Baseline matching logic
* Interpretable outputs showing *why* a service is prioritized

---

## Expected Outputs

Reviewers should expect to see:

* 🧩 **Service ranking tables** per profile
* 📊 **Match quality summaries** across groups
* 🧠 **Feature contribution explanations** for recommendations
* 🧾 **Aggregate summaries** for program planning

No individual is labeled or scored for punishment.

---

## Methods (Plain English)

The framework uses:

* Baseline interpretable models (e.g., logistic regression)
* Rule‑informed feature engineering grounded in reentry practice
* Ranking logic to prioritize services by relevance

Evaluation focuses on:

* Stability of recommendations
* Alignment with practitioner expectations
* Equity across demographic groups

---

## Data Sources

This project is designed to work with:

* Reentry needs assessments (aggregated or synthetic examples in this repo)
* Program availability data
* Contextual constraints (location, eligibility, capacity)

> **Privacy Notice:**
> No personally identifiable information (PII) is included. Synthetic or de‑identified examples are used for demonstration.

---

## Responsible Use & Ethics

**Intended Use**

* Supporting human‑led case management
* Improving service alignment and engagement
* Informing program design and evaluation

**Not Intended For**

* Predicting criminal behavior
* Punitive supervision decisions
* Automated denial of services

**Ethical Commitments**

* Avoid deficit‑based labeling
* Center dignity and agency
* Maintain transparency and explainability

---

## Known Limitations

* Service availability varies by location and time
* Needs data may be incomplete or self‑reported
* Matching quality depends on program metadata quality

Human judgment and lived experience remain essential.

---

## Roadmap

* [ ] Expand to multi‑service sequencing
* [ ] Incorporate longitudinal outcomes
* [ ] Validate with practitioner feedback
* [ ] Publish a reentry‑focused practitioner brief

---

## Citation

If you use or reference this work, please cite using the repository citation file.

---

## Author

**Barbara D. Gaskins**
Applied Data Science · Reentry · Criminal Justice Reform

> *Right support, right time, right fit.*
