# Dataset and limitations

- `data/sms_spam_collection.tsv`: [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection), Almeida and Hidalgo, CC BY 4.0. Labels: ham and spam. Spam is not necessarily financial fraud.
- `data/nigeria_scam_samples.csv`: repository-provided Nigerian examples, 12 scam and 12 ham rows in the inspected version. Collection method and real-world provenance are not documented; treat as illustrative, not a representative benchmark.

The evaluation removes missing/empty rows, normalized exact duplicates and conflicting labels within each source. It excludes local examples overlapping the UCI data. It fits TF-IDF and logistic regression only on the stratified UCI training split (80%, seed 42). The remaining 20% is held out. Local examples are a separate small external check. Near-duplicate leakage remains possible. No claim is made about real-world scam detection, calibrated probabilities or Gemini accuracy.
