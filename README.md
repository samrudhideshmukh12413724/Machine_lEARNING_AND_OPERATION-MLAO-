# Assignment 3: Feature Engineering Pipeline for Machine Learning

## Title
Design and Implement a Feature Engineering Pipeline for Machine Learning

## Dataset
Titanic Dataset (`data/Titanic-Dataset.csv` — 891 rows, 12 columns)

## Project Structure
```text
assignement 3/
├── data/
│   └── Titanic-Dataset.csv
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── feature_selection.py
│   └── pipeline.py
├── models/
│   └── feature_pipeline.pkl
├── output/
│   └── transformed_data.csv
├── screenshots/
├── main.py
├── requirement.txt
└── README.md
```

## Libraries Used
- `pandas`
- `numpy`
- `scikit-learn`
- `joblib`

## How to Run (Execution Steps)

1. **Install dependencies**:
   ```bash
   pip install -r requirement.txt
   ```

2. **Execute the Feature Engineering Pipeline**:
   ```bash
   python main.py
   ```
   *(Optional: pass custom parameters with zero hardcoding)*:
   ```bash
   python main.py --dataset data/Titanic-Dataset.csv --target Survived --k 10 --model-path models/feature_pipeline.pkl --output-path output/transformed_data.csv
   ```

3. **Verify Outputs**:
   - Saved reusable pipeline: `models/feature_pipeline.pkl`
   - Transformed ML-ready dataset: `output/transformed_data.csv` (891 rows x 10 selected features)

## Steps Performed in Pipeline

1. Loaded the Titanic dataset (`data/Titanic-Dataset.csv`)
2. Explored schema, missing values, and duplicate records
3. Separated feature matrix `X` (`(891, 11)`) and target `Survived` (`(891,)`)
4. Imputed missing numerical values (`median`) and categorical values (`most_frequent`)
5. Scaled numerical features using `StandardScaler`
6. Encoded categorical features using `OneHotEncoder(handle_unknown="ignore")`
7. Selected top 10 features using `SelectKBest(score_func=f_classif, k=10)`
8. Built a reusable `Pipeline` combining `ColumnTransformer` and `SelectKBest`
9. Saved the fitted pipeline as `models/feature_pipeline.pkl` and exported `output/transformed_data.csv`
10. Reloaded the saved pipeline and verified inference transformation on sample rows (`(5, 10)`)
