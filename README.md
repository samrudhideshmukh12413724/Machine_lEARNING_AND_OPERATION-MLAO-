# MLOps CI/CD Pipeline

This project demonstrates a CI/CD pipeline for a simple Machine Learning
application using GitHub Actions.

## Pipeline

Code Commit → Build → Test → Deploy

## Machine Learning Model

The project uses the Iris dataset and Logistic Regression.

## Testing

Unit tests are implemented using pytest.

## CI/CD

GitHub Actions automatically:

1. Checks out the repository
2. Sets up Python 3.11
3. Installs dependencies
4. Runs unit tests
5. Simulates deployment after successful tests on the main branch