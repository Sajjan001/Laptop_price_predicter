import pickle

# Load the saved pipeline
pipe = pickle.load(open("pipe.pkl", "rb"))

# Print the pipeline structure
print("Pipeline structure:\n", pipe)

# Check feature names (if available)
try:
    print("\nFeature names in pipeline:\n", pipe.feature_names_in_)
except:
    print("\nNo .feature_names_in_ attribute found.")

# Check if it contains a ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer

if isinstance(pipe, Pipeline):
    for name, step in pipe.steps:
        if isinstance(step, ColumnTransformer):
            print("\nColumnTransformer found:")
            for name, trans, cols in step.transformers:
                print(f" - Transformer: {name}, Columns: {cols}, Type: {type(trans)}")
        else:
            print(f"Step: {name}, Type: {type(step)}")
else:
    print("pipe.pkl is not a scikit-learn Pipeline.")
