import argparse
import os
import pandas as pd

from src.preprocessing import (
    load_data,
    explore_data,
    remove_duplicates,
    separate_features_target
)

from src.pipeline import (
    fit_transform_pipeline,
    save_pipeline,
    load_pipeline
)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Configurable Feature Engineering Pipeline for Machine Learning"
    )
    parser.add_argument(
        "--dataset",
        default="data/Titanic-Dataset.csv",
        help="Path to input CSV dataset (default: data/Titanic-Dataset.csv)"
    )
    parser.add_argument(
        "--target",
        default=None,
        help="Name of the target column (default: 'Survived' if present, else last column)"
    )
    parser.add_argument(
        "--k",
        type=int,
        default=10,
        help="Number of top features to select via SelectKBest (default: 10)"
    )
    parser.add_argument(
        "--model-path",
        default="models/feature_pipeline.pkl",
        help="Output path for the serialized pipeline (default: models/feature_pipeline.pkl)"
    )
    parser.add_argument(
        "--output-path",
        default="output/transformed_data.csv",
        help="Output path for transformed CSV (default: output/transformed_data.csv)"
    )
    parser.add_argument(
        "--sample-rows",
        type=int,
        default=5,
        help="Number of sample rows to test pipeline reload inference (default: 5)"
    )
    return parser.parse_args()


def main():
    args = parse_args()

    print("=" * 60)
    print(f"FEATURE ENGINEERING PIPELINE - {os.path.basename(args.dataset)}")
    print("=" * 60)

    # Load Dataset
    df = load_data(args.dataset)

    # Explore Dataset
    explore_data(df)

    # Remove Duplicates
    df = remove_duplicates(df)

    # Separate Features and Target
    X, y = separate_features_target(df, target_col=args.target)

    # Build Pipeline & Transform Data
    pipeline, X_transformed = fit_transform_pipeline(X, y, k=args.k)

    # Save Pipeline
    save_pipeline(pipeline, path=args.model_path)

    # Convert transformed sparse/dense data to DataFrame with selected feature names
    dense_data = X_transformed.toarray() if hasattr(X_transformed, "toarray") else X_transformed
    feature_names = pipeline.get_feature_names_out()
    transformed_df = pd.DataFrame(dense_data, columns=feature_names)

    # Save transformed data
    output_dir = os.path.dirname(args.output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    transformed_df.to_csv(args.output_path, index=False)

    print("\nTransformed Dataset Saved Successfully!")
    print(args.output_path)

    # Load saved pipeline
    loaded_pipeline = load_pipeline(path=args.model_path)

    # Transform sample rows using reloaded pipeline
    sample = X.head(args.sample_rows)
    sample_transformed = loaded_pipeline.transform(sample)

    print("\nSample Data Transformation Successful!")
    print("Shape:", sample_transformed.shape)

    print("\nAssignment Completed Successfully!")


if __name__ == "__main__":
    main()