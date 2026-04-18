Dataset: UCI Heart Disease (processed Cleveland)

Observations:
- 303 rows
- 297 rows (after deleting incomplete patient data)
- 14 total columns
- 13 input features
- 1 target column
- 6 missing values marked as "?"
- Target values are 0, 1, 2, 3, 4
- For this project, target will be converted to binary:
  - 0 = no heart disease
  - 1,2,3,4 = heart disease present

Preprocessing decisions:
- Remove rows containing missing values
- Split data into features (X) and target (y)
- Use 80/20 train-test split
- Standardize features
- Apply PCA for quantum model, starting with 4 components
