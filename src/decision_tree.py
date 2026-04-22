import preprocess
import json
import time
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    classification_report,
    accuracy_score,
    roc_auc_score,
    f1_score,
    precision_score,
    recall_score,
)
from preprocess import X_train, X_test, y_train, y_test, X

dtc = DecisionTreeClassifier()
dtc.fit(X_train, y_train)

# inference time per sample
start = time.perf_counter()
y_pred = dtc.predict(X_test)
end = time.perf_counter()
inference_ms = ((end - start) / len(X_test)) * 1000

# --- string report (unchanged, still usable as before) ---
def store_dtc():
    return classification_report(y_test, y_pred)

dtc_results = store_dtc()

# metrics dict
dtc_metrics = {
    "accuracy":     round(accuracy_score(y_test, y_pred), 4),
    "auc_roc":      round(roc_auc_score(y_test, y_pred), 4),
    "f1":           round(f1_score(y_test, y_pred), 4),
    "precision":    round(precision_score(y_test, y_pred), 4),
    "recall":       round(recall_score(y_test, y_pred), 4),
    "inference_ms": round(inference_ms, 4),
}

# save info to shared result file
# Load existing results if file exists, otherwise start fresh
try:
    with open("data/classical_results.json", "r") as f:
        all_results = json.load(f)
except FileNotFoundError:
    all_results = {}

all_results["Decision Tree"] = dtc_metrics

with open("data/classical_results.json", "w") as f:
    json.dump(all_results, f, indent=2)

print("Decision Tree metrics saved to data/classical_results.json")
print(dtc_results)
