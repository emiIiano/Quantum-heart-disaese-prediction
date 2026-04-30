# Heart Disease Prediction: Model Comparison Report

---

## 1. Summary

Logistic Regression is the strongest performer in this experiment, achieving the highest accuracy (85.0%), AUC-ROC (0.846), and F1 score (0.830) while running in under 0.01ms per prediction. The Variational Quantum Classifier (VQC) matches the Decision Tree on accuracy (80.0%) but trails every classical model on F1 score (0.739) and recall (0.607), while requiring 4.57ms per inference and 113.9 seconds to train — roughly 450× slower inference than Logistic Regression. In its current configuration, the quantum model offers no performance advantage over classical methods and introduces substantial practical costs.

---

## 2. Model-by-Model Breakdown

### Decision Tree
- **Accuracy:** 80.0% | **AUC-ROC:** 0.799 | **F1:** 0.786
- The Decision Tree achieves balanced precision and recall (both 0.786), meaning it makes similar types of errors in both directions — it neither over-predicts nor under-predicts disease at a notable rate.
- It is the weakest classifier by AUC-ROC (0.799), suggesting its probability estimates are less well-calibrated than the other models, limiting its usefulness for threshold-sensitive clinical decisions.
- Its 0.01ms inference time makes it operationally trivial to deploy, but its lower overall performance means there is little reason to prefer it over Logistic Regression in this context.

### Random Forest
- **Accuracy:** 81.7% | **AUC-ROC:** 0.810 | **F1:** 0.784
- The Random Forest shows a notable imbalance between precision (0.870) and recall (0.714). It is conservative in predicting disease — when it predicts a positive, it is usually right, but it misses 28.6% of true disease cases (false negatives).
- In a clinical screening context, missing true cases is typically more harmful than a false alarm, making this precision/recall tradeoff a meaningful concern.
- The ensemble approach offers marginal accuracy gain over the Decision Tree (+1.7 percentage points) but does not close the gap with Logistic Regression.

### Logistic Regression
- **Accuracy:** 85.0% | **AUC-ROC:** 0.846 | **F1:** 0.830
- Logistic Regression is the best model across accuracy, AUC-ROC, and F1. Its precision (0.880) and recall (0.786) are both competitive, offering a better balance than the Random Forest.
- Its AUC-ROC of 0.846 is the highest in this comparison, indicating it produces the most reliable probability rankings — an important property when a clinician needs to prioritize patients by risk level.
- Using all 13 features, Logistic Regression likely benefits from the richer feature set, including clinically significant variables that are absent from the 4-feature quantum input.
- Its near-instantaneous inference time and interpretable coefficients further support its suitability for clinical deployment.

### VQC (Quantum)
- **Accuracy:** 80.0% | **AUC-ROC:** 0.788 | **F1:** 0.739
- The VQC achieves the same accuracy as the Decision Tree (80.0%) but has the lowest F1 score (0.739) and the lowest recall (0.607) of all models. It correctly identifies only 60.7% of true disease cases — meaning it misses nearly 4 in 10 patients who actually have heart disease.
- Its precision is the highest of all models (0.944), indicating that its positive predictions are very reliable, but this comes at the cost of being highly conservative and missing a large fraction of true positives. In a clinical screening context, this is an unfavorable tradeoff.
- Training required 113.9 seconds via COBYLA with maxiter=100. This is a classical simulation on a statevector backend, meaning no actual quantum hardware was used and no quantum speedup applies.
- Inference at 4.57ms per sample is slow relative to all classical models, which is expected given the circuit simulation overhead.

---

## 3. Quantum vs. Classical: Honest Assessment

The VQC does not outperform classical models on any metric except precision, and that precision advantage is achieved by being overly conservative — flagging fewer patients as at-risk, which is demonstrably the wrong tradeoff for a medical screening task.

**The computational cost is substantial and unjustified by the results:**

| Dimension | VQC | Best Classical (LR) |
|---|---|---|
| Accuracy | 80.0% | 85.0% |
| F1 | 0.739 | 0.830 |
| Recall | 0.607 | 0.786 |
| Training time | 113.9s | <1s |
| Inference time | 4.57ms | 0.01ms |

**On feature reduction:** The VQC was constrained to 4 features due to qubit limitations, while classical models used all 13. This is not a minor caveat — it is a structural disadvantage. The 9 omitted features likely include clinically significant predictors (e.g., number of major vessels, thalassemia type, ST depression), and it is not possible from this experiment to determine how much of the VQC's performance gap is attributable to the algorithm itself versus information loss from the reduced feature set. Even if a 13-qubit VQC were feasible, circuit depth would grow substantially, compounding training and simulation costs.

**An important note on fairness of comparison:** the VQC is operating with roughly 69% fewer input features. A logistic regression trained on the same 4 features might score similarly to the VQC, which would suggest the VQC is not extracting meaningful quantum-specific structure from the data — it is simply limited by its inputs. This experiment does not include that control, which is a gap in the analysis (see Section 5).

---

## 4. Recommendation

**Deploy Logistic Regression for clinical use.**

Logistic Regression is recommended for the following concrete reasons:

1. **Highest predictive performance** on accuracy (85.0%), AUC-ROC (0.846), and F1 (0.830) across all four models tested.