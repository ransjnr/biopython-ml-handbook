"""Model training / evaluation helpers (Hours 5-6)."""
from __future__ import annotations
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (classification_report, confusion_matrix,
                             roc_auc_score)


def split(X, y, test_size=0.2, seed=42):
    """Stratified train/test split (keeps class proportions)."""
    return train_test_split(X, y, test_size=test_size, stratify=y, random_state=seed)


def train_random_forest(X_train, y_train, n_estimators=300, seed=42):
    model = RandomForestClassifier(n_estimators=n_estimators, random_state=seed)
    model.fit(X_train, y_train)
    return model


def evaluate_classifier(model, X_test, y_test) -> dict:
    """Print a report and return key metrics as a dict."""
    y_pred = model.predict(X_test)
    metrics = {"confusion_matrix": confusion_matrix(y_test, y_pred)}
    print(classification_report(y_test, y_pred))
    if hasattr(model, "predict_proba"):
        y_prob = model.predict_proba(X_test)[:, 1]
        metrics["roc_auc"] = roc_auc_score(y_test, y_prob)
        print("ROC-AUC:", round(metrics["roc_auc"], 3))
    return metrics


def build_cnn(seq_len, n_filters=(32, 64), dropout=0.4):
    """Build a small 1D-CNN for one-hot DNA. Imports TensorFlow lazily."""
    from tensorflow.keras import layers, models
    import tensorflow as tf
    model = models.Sequential([
        layers.Input(shape=(seq_len, 4)),
        layers.Conv1D(n_filters[0], kernel_size=8, activation="relu"),
        layers.MaxPooling1D(2),
        layers.Conv1D(n_filters[1], kernel_size=4, activation="relu"),
        layers.GlobalMaxPooling1D(),
        layers.Dense(32, activation="relu"),
        layers.Dropout(dropout),
        layers.Dense(1, activation="sigmoid"),
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy",
                  metrics=["accuracy", tf.keras.metrics.AUC(name="auc")])
    return model
