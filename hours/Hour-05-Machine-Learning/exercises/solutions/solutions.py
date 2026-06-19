"""Hour 5 — solutions."""
import pandas as pd
from sklearn.svm import SVC
from sklearn.model_selection import cross_val_score
from sklearn.metrics import roc_auc_score, confusion_matrix
from bioml.models import split

data = pd.read_csv("data/processed/promoter_kmers.csv")
X = data.drop(columns=["id", "label"]); y = data["label"]
X_tr, X_te, y_tr, y_te = split(X, y)

# 1
svm = SVC(probability=True).fit(X_tr, y_tr)
print("SVM ROC-AUC:", round(roc_auc_score(y_te, svm.predict_proba(X_te)[:, 1]), 3))

# 2
print(confusion_matrix(y_te, svm.predict(X_te)))

# 3
s = cross_val_score(svm, X, y, cv=5, scoring="f1")
print(f"F1: {s.mean():.3f} +/- {s.std():.3f}")

# 4
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators=300, random_state=42).fit(X_tr, y_tr)
print(pd.Series(rf.feature_importances_, index=X.columns).nlargest(5))
