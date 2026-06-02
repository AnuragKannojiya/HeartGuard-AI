# HeartGuard AI ML Workspace

Place raw datasets in `ml/data/raw/`. The default training script expects a UCI-style heart disease CSV named `heart.csv`.

Expected columns:

```text
age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal, target
```

The script trains a preprocessing pipeline plus logistic regression and random forest candidates, selects the best validation ROC AUC, and exports a `skops` model artifact when available.

The initial dataset commonly used for demos is small. Do not treat results as clinically validated without a separate validation program.

