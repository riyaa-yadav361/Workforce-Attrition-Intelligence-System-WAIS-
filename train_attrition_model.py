# Import the pandas library for working with datasets (CSV files, tables, etc.)
import pandas as pd

# Import joblib to save and load machine learning models
import joblib

# Import train_test_split to divide data into training and testing sets
from sklearn.model_selection import train_test_split

# Import LabelEncoder to convert text values into numerical values
from sklearn.preprocessing import LabelEncoder

# Import Logistic Regression classification algorithm
from sklearn.linear_model import LogisticRegression

# Import Decision Tree classification algorithm
from sklearn.tree import DecisionTreeClassifier

# Import Random Forest classification algorithm
from sklearn.ensemble import RandomForestClassifier

# Import F1 Score metric for evaluating model performance
from sklearn.metrics import f1_score


# This condition ensures the code runs only when this file
# is executed directly and not when imported as a module
if __name__ == '__main__':

    # Read the employee attrition dataset from CSV file
    df = pd.read_csv('data/HR_Employee_Attrition.csv')

    # Create a list of columns that should be removed if they exist
    # These columns are either constant or unnecessary for prediction
    drop_cols = [
        c for c in [
            'EmployeeCount',
            'Over18',
            'StandardHours',
            'EmployeeNumber'
        ]
        if c in df.columns
    ]

    # Remove the unwanted columns from the dataframe
    # errors='ignore' prevents errors if a column doesn't exist
    df = df.drop(columns=drop_cols, errors='ignore')

    # Convert Attrition values:
    # Yes -> 1 (employee left)
    # No  -> 0 (employee stayed)
    df['Attrition'] = df['Attrition'].map({
        'Yes': 1,
        'No': 0
    })

    # Find all columns containing text/string values
    categorical_cols = df.select_dtypes(
        include=['object']
    ).columns.tolist()

    # Create a LabelEncoder object
    # Used to convert text categories into numbers
    encoder = LabelEncoder()

    # Loop through every categorical column
    for col in categorical_cols:

        # Convert values to string and encode them into integers
        # Example:
        # Male -> 1
        # Female -> 0
        df[col] = encoder.fit_transform(
            df[col].astype(str)
        )

    # Create feature matrix X
    # Select all columns except Attrition
    X = df[
        [col for col in df.columns if col != 'Attrition']
    ]

    # Create target variable y
    # This is what we want to predict
    y = df['Attrition']

    # Split data into training and testing sets
    # test_size=0.22 means 22% data for testing
    # random_state=42 ensures reproducible results
    # stratify=y maintains class distribution
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.22,
        random_state=42,
        stratify=y
    )

    # Dictionary containing multiple machine learning models
    models = {

        # Logistic Regression model
        'logistic': LogisticRegression(
            max_iter=1200,      # Maximum training iterations
            random_state=42     # Fixed randomness
        ),

        # Decision Tree model
        'tree': DecisionTreeClassifier(
            random_state=42
        ),

        # Random Forest model
        'forest': RandomForestClassifier(
            n_estimators=140,   # Number of trees
            random_state=42
        )
    }

    # Variable to store the best-performing model
    best_model = None

    # Variable to store highest F1 score found
    best_f1 = 0.0

    # Variable to store name of best model
    best_name = ''

    # Loop through each model in the dictionary
    for name, model in models.items():

        # Train the model using training data
        model.fit(X_train, y_train)

        # Predict results on test data
        y_pred = model.predict(X_test)

        # Calculate F1 Score
        # F1 Score balances Precision and Recall
        f1 = f1_score(y_test, y_pred)

        # Print model name and its F1 score
        print(name, 'f1', f1)

        # Check if current model performs better
        if f1 > best_f1:

            # Update best F1 score
            best_f1 = f1

            # Save current model as best model
            best_model = model

            # Save model name
            best_name = name

    # After all models have been tested
    if best_model is not None:

        # Save the best model to disk
        # File will be created in model folder
        joblib.dump(
            best_model,
            'model/attrition_model.pkl'
        )

        # Print confirmation message
        print(
            'Saved best model:',
            best_name,
            'with f1 score',
            best_f1
        )

    else:
        # This runs if no model was selected
        print('No model saved.')