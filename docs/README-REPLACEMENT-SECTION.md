# Proposed README edits (review before merging)

Replace the existing Model Performance section and remove the unverified Vercel-Deployed badge. Replace claims about secure local storage with browser local storage (not a secret vault). Remove undocumented claims about international financial scam datasets.

## Reproducible model evaluation

Run `python scripts/evaluate.py` from the repository root. The generated `reports/evaluation.json` contains accuracy, positive-class precision, recall, F1, ROC-AUC, confusion matrix, dataset hashes and sample counts. See `notebooks/evaluation.ipynb` for an explanation and `docs/DATASET.md` for limitations. Results are for the ML-only experimental pipeline, not the hybrid system or deployed model. No numerical claims are published until a real run is verified.

## Development disclosure

This is a personal learning project built using AI-assisted development tools. The author is learning Python, backend development and machine learning, including TF-IDF and logistic regression. The project is not a production fraud detection service.

## Deployment

See `docs/DEPLOYMENT.md`. Live demo links will be added after verification.
