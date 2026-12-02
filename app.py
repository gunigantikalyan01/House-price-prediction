import pickle
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Load your trained LinearRegression model
MODEL_PATH = "house_price_predictions.pkl"
with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# Exact feature names from your model
FEATURES = [
    "bedrooms",
    "bathrooms",
    "sqft_living",
    "sqft_lot",
    "floors",
    "waterfront",
    "view",
    "condition",
    "sqft_above",
    "sqft_basement",
    "yr_built",
    "yr_renovated",
    "city",
]

# City encoding mapping
CITY_MAPPING = {
    "Algona": 0,
    "Auburn": 1,
    "Beaux Arts Village": 2,
    "Bellevue": 3,
    "Black Diamond": 4,
    "Bothell": 5,
    "Burien": 6,
    "Carnation": 7,
    "Clyde Hill": 8,
    "Covington": 9,
    "Des Moines": 10,
    "Duvall": 11,
    "Enumclaw": 12,
    "Fall City": 13,
    "Federal Way": 14,
    "Inglewood-Finn Hill": 15,
    "Issaquah": 16,
    "Kenmore": 17,
    "Kent": 18,
    "Kirkland": 19,
    "Lake Forest Park": 20,
    "Maple Valley": 21,
    "Medina": 22,
    "Mercer Island": 23,
    "Milton": 24,
    "Newcastle": 25,
    "Normandy Park": 26,
    "North Bend": 27,
    "Pacific": 28,
    "Preston": 29,
    "Ravensdale": 30,
    "Redmond": 31,
    "Renton": 32,
    "Sammamish": 33,
    "SeaTac": 34,
    "Seattle": 35,
    "Shoreline": 36,
    "Skykomish": 37,
    "Snoqualmie": 38,
    "Snoqualmie Pass": 39,
    "Tukwila": 40,
    "Vashon": 41,
    "Woodinville": 42,
    "Yarrow Point": 43,
}


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    error_message = None
    selected_city = "Seattle"

    if request.method == "POST":
        try:
            selected_city = request.form["city"]
            if selected_city not in CITY_MAPPING:
                raise ValueError(f"Invalid city selected: {selected_city}")

            city_encoded = CITY_MAPPING[selected_city]

            # Collect form values in the exact order of feature_names_in_
            input_data = {
                "bedrooms": [float(request.form["bedrooms"])],
                "bathrooms": [float(request.form["bathrooms"])],
                "sqft_living": [float(request.form["sqft_living"])],
                "sqft_lot": [float(request.form["sqft_lot"])],
                "floors": [float(request.form["floors"])],
                "waterfront": [int(request.form["waterfront"])],
                "view": [int(request.form["view"])],
                "condition": [int(request.form["condition"])],
                "sqft_above": [float(request.form["sqft_above"])],
                "sqft_basement": [float(request.form["sqft_basement"])],
                "yr_built": [int(request.form["yr_built"])],
                "yr_renovated": [int(request.form["yr_renovated"])],
                "city": [float(city_encoded)],
            }

            df = pd.DataFrame(input_data, columns=FEATURES)
            raw_prediction=model.predict(df)
            predicted_price = float(raw_prediction.ravel()[0])
            prediction = f"${predicted_price:,.2f}"

        except Exception as e:
            error_message = f"Error making prediction: {str(e)}"

    return render_template(
        "index.html",
        cities=list(CITY_MAPPING.keys()),
        selected_city=selected_city,
        prediction=prediction,
        error_message=error_message,
    )


if __name__ == "__main__":
    app.run(debug=True)
