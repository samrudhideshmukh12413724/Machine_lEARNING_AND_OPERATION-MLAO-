import os
import joblib

from sklearn.pipeline import Pipeline

from src.feature_selection import create_preprocessor, feature_selector


def build_pipeline(X, k=10):
    """
    Build the complete feature engineering pipeline with configurable k.
    """
    preprocessor = create_preprocessor(X)

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("feature_selection", feature_selector(k=k))
    ])

    return pipeline


def fit_transform_pipeline(X, y, k=10):
    """
    Train the pipeline and transform the dataset.
    """
    pipeline = build_pipeline(X, k=k)

    X_transformed = pipeline.fit_transform(X, y)
    preprocessor = pipeline.named_steps["preprocessor"]
    selector = pipeline.named_steps["feature_selection"]
    selected_indices = selector.get_support(indices=True)
    selected_names = preprocessor.get_feature_names_out()[selected_indices].tolist()

    print("\nSelected Feature Indices:")
    print(selected_indices)

    print("\nSelected Features:")
    for name in selected_names:
        print(f" - {name}")

    print("\n========== PIPELINE COMPLETED ==========")
    print(f"Original Dataset Shape     : {X.shape}")
    print(f"Transformed Dataset Shape  : {X_transformed.shape}")

    return pipeline, X_transformed


def save_pipeline(pipeline, path="models/feature_pipeline.pkl"):
    """
    Save the trained pipeline to disk.
    """
    parent_dir = os.path.dirname(path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    joblib.dump(pipeline, path)

    print(f"\nPipeline saved successfully!")
    print(f"Location: {path}")


def load_pipeline(path="models/feature_pipeline.pkl"):
    """
    Load a previously saved pipeline from disk.
    """
    pipeline = joblib.load(path)

    print("\nPipeline loaded successfully!")

    return pipeline