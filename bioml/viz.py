"""Plotting helpers (matplotlib). Used in Hours 1, 5 and 6."""
from __future__ import annotations
import numpy as np
import matplotlib.pyplot as plt


def plot_gc(positions, values, title="Sliding-window GC content"):
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.plot(positions, values, color="#127A4E", lw=1.6)
    ax.axhline(np.mean(values), color="#E08A2B", ls="--",
               label=f"mean {np.mean(values):.1f}%")
    ax.set_xlabel("Position (bp)"); ax.set_ylabel("GC content (%)")
    ax.set_title(title); ax.legend(); ax.grid(alpha=0.3)
    return fig


def plot_confusion_matrix(cm, labels=("0", "1")):
    fig, ax = plt.subplots(figsize=(4, 4))
    ax.imshow(cm, cmap="BuGn")
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            ax.text(j, i, int(cm[i, j]), ha="center", va="center", fontweight="bold")
    ax.set_xticks(range(len(labels))); ax.set_yticks(range(len(labels)))
    ax.set_xticklabels([f"Pred {l}" for l in labels])
    ax.set_yticklabels([f"True {l}" for l in labels])
    ax.set_title("Confusion matrix")
    return fig


def plot_roc(y_test, y_prob):
    from sklearn.metrics import roc_curve, roc_auc_score
    fpr, tpr, _ = roc_curve(y_test, y_prob)
    auc = roc_auc_score(y_test, y_prob)
    fig, ax = plt.subplots(figsize=(4.5, 4))
    ax.plot(fpr, tpr, color="#127A4E", lw=2, label=f"AUC = {auc:.3f}")
    ax.plot([0, 1], [0, 1], ls="--", color="grey", label="Random")
    ax.set_xlabel("False positive rate"); ax.set_ylabel("True positive rate")
    ax.set_title("ROC curve"); ax.legend(loc="lower right"); ax.grid(alpha=0.3)
    return fig


def plot_training_history(history):
    """Plot Keras training vs validation accuracy/loss."""
    h = history.history
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.2))
    axes[0].plot(h.get("accuracy", []), label="train")
    axes[0].plot(h.get("val_accuracy", []), label="val")
    axes[0].set_title("Accuracy"); axes[0].legend(); axes[0].grid(alpha=0.3)
    axes[1].plot(h.get("loss", []), label="train")
    axes[1].plot(h.get("val_loss", []), label="val")
    axes[1].set_title("Loss"); axes[1].legend(); axes[1].grid(alpha=0.3)
    return fig
