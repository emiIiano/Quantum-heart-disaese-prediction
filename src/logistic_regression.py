import json
import time
from preprocess import X_train, X_test, y_train, y_test
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    roc_auc_score,
    f1_score,
    precision_score,
    recall_score,
)

lr_model = LogisticRegression(max_iter=1000)
lr_model.fit(X_train, y_train)

# inference time per sample
start = time.perf_counter()
y_pred = lr_model.predict(X_test)
end = time.perf_counter()
inference_ms = ((end - start) / len(X_test)) * 1000

# string report
def store_lr():
    return classification_report(y_test, y_pred)

lr_results = store_lr()

# metrics dict 
lr_metrics = {
    "accuracy":     round(accuracy_score(y_test, y_pred), 4),
    "auc_roc":      round(roc_auc_score(y_test, y_pred), 4),
    "f1":           round(f1_score(y_test, y_pred), 4),
    "precision":    round(precision_score(y_test, y_pred), 4),
    "recall":       round(recall_score(y_test, y_pred), 4),
    "inference_ms": round(inference_ms, 4),
}

# save info to shared result file
try:
    with open("data/classical_results.json", "r") as f:
        all_results = json.load(f)
except FileNotFoundError:
    all_results = {}

all_results["Logistic Regression"] = lr_metrics

with open("data/classical_results.json", "w") as f:
    json.dump(all_results, f, indent=2)

print("Logistic Regression metrics saved to data/classical_results.json")
print(lr_results)
print(lr_model.coef_)
