# Screenshots Guide (Organized by Assignment Steps)

Save your terminal and MLflow UI screenshots inside the corresponding step folder below. Each folder matches a step in the Assignment 2 workflow and the Procedure section of the report.

| Folder | Work Done in This Step | Screenshot to Save |
| :--- | :--- | :--- |
| `Step_1_Setup_and_Dataset_Loading/` | Install packages from `requirements.txt`, load `Titanic-Dataset.csv` (891 rows, 12 columns), inspect schema & missing values. | Terminal showing `pip install -r requirements.txt` / dataset shape & info output. |
| `Step_2_Data_Preprocessing_and_EDA/` | Impute `Age` (median) & `Embarked` (mode), drop unused columns, encode `Sex` & `Embarked`, engineer `FamilySize` & `IsAlone`, save `Titanic-Cleaned.csv`, generate EDA plots. | Terminal output showing cleaned shape `(891, 11)` and/or EDA plots in `artifacts/`. |
| `Step_3_Train_Test_Split_and_Scaling/` | Perform 80/20 stratified split (712 train / 179 test) and fit `StandardScaler` on `Age`, `Fare`, `FamilySize` (`models/scaler.pkl`). | Terminal showing train/test shapes & scaling completion. |
| `Step_4_Model_Training_and_MLflow_Tracking/` | Train `Logistic_Regression`, `Decision_Tree`, and `Random_Forest`; log params, metrics (`accuracy`, `precision`, `recall`, `f1_score`), confusion matrices, classification reports, and models to MLflow. | Terminal running `python src\train.py` + MLflow UI run details & artifacts tab. |
| `Step_5_Experiment_Comparison_and_Best_Model/` | Compare all 3 runs in terminal & MLflow UI (`Titanic_Survival_Prediction`) and select `Random_Forest` (Accuracy `0.8101`, F1 `0.7302`) as best model. | Terminal comparison table + MLflow UI experiment comparison table/chart. |
| `Step_6_Model_Registration_in_MLflow/` | Register best model in MLflow Model Registry as `TitanicBestModel` and verify version details in the UI. | Terminal showing `Best model registered as: TitanicBestModel` + MLflow UI **Models** tab. |
