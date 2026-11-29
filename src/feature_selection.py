from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.feature_selection import SelectKBest, f_classif


def create_preprocessor(X, num_strategy="median", cat_strategy="most_frequent"):
    """
    Create preprocessing pipeline dynamically for any numerical and categorical columns.
    """
    numerical_features = X.select_dtypes(include=["number"]).columns.tolist()
    categorical_features = X.select_dtypes(include=["object", "category", "string", "bool"]).columns.tolist()

    print("\nNumerical Features:")
    print(numerical_features)

    print("\nCategorical Features:")
    print(categorical_features)

    transformers = []

    if numerical_features:
        numerical_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy=num_strategy)),
            ("scaler", StandardScaler())
        ])
        transformers.append(("num", numerical_pipeline, numerical_features))

    if categorical_features:
        categorical_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy=cat_strategy)),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ])
        transformers.append(("cat", categorical_pipeline, categorical_features))

    preprocessor = ColumnTransformer(transformers)

    return preprocessor


def feature_selector(k=10, score_func=f_classif):
    """
    Select top K features using the specified statistical scoring function.
    """
    selector = SelectKBest(
        score_func=score_func,
        k=k
    )

    return selector
