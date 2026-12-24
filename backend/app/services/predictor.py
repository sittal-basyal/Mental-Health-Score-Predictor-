import pandas as pd

# Countries the model saw by name; all others were grouped as "Other"
KNOWN_COUNTRIES = {
    "Australia", "Canada", "France", "Germany", "India",
    "Mexico", "Spain", "Turkey", "UK", "USA",
}


def predict_mental_health(model, input_data: dict) -> float:
    """
    Generate a mental health score prediction
    using the trained Scikit-learn pipeline.
    """

    # Convert input into a DataFrame
    row = dict(input_data)
    country = row.pop("Country")
    row["Grouped_Country"] = country if country in KNOWN_COUNTRIES else "Other"
    input_df = pd.DataFrame([row])

    # Generate prediction
    prediction = model.predict(input_df)

    return float(prediction[0])