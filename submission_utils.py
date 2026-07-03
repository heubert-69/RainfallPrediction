import pandas as pd
import numpy as np
import joblib


model = joblib.load("mlruns/682152436356548649/models/m-8f302f3dd675475088ef9ed8ab7dd604/artifacts/model.pkl")

test = pd.read_csv("data/test.csv")

test_id = test["id"]

test = test.drop(columns=["id"], axis=1)

preds = model.predict_proba(test)[:, 1]

submission = pd.DataFrame({
    "id": test_id,
    "rainfall": preds
})

submission.to_csv("rainfall_submission.csv", index=False)

print("Submission Finished!")
