
from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)



model = joblib.load("model-RFR.pkl")
app.jinja_env.globals["labels"] = model.labels
data = pd.read_csv("laptop-price-data-processed.csv")

FEATURES = [
    "Brand",
    "Condition",
    "GPU",
    "Processor",
    "Processor Speed",
    "Storage Type",
    "Hard Drive Capacity",
    "SSD Capacity",
    "Ram Size"
]

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None

    if request.method == "POST":

        values = [float(request.form[name]) for name in FEATURES]

        input_data = pd.DataFrame([values], columns=FEATURES)

        result = model.predict(input_data)[0]

        prediction = round(result, 2)

    options = {name: sorted(data[name].unique().tolist()) for name in FEATURES}

    return render_template(
        "index.html",
        options=options,
        prediction=prediction
    )


if __name__ == "__main__":
    app.run()
