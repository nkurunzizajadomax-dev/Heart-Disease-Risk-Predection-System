from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
import traceback


app = Flask(__name__)


model_path = "deployment/best_model.pkl"
feature_path = "deployment/feature_columns.txt"
class_path = "deployment/class_names.txt"


model = joblib.load(model_path)


with open(feature_path, "r") as f:
    feature_columns = [line.strip() for line in f.readlines()]

with open(class_path, "r") as f:
    class_names = [line.strip() for line in f.readlines()]


@app.route("/")
def home():
    return render_template("index_25rp21649.html")  

@app.route("/favicon.ico")
def favicon():
    return "", 204


@app.route("/api/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No input data provided"}), 400

        
        input_df = pd.DataFrame([data])

    
        categorical_cols = ['sex', 'cp', 'fbs', 'restecg', 'exang', 'slope', 'thal']

       
        input_df = pd.get_dummies(input_df, columns=categorical_cols, prefix_sep='_')

       
        for col in feature_columns:
            if col not in input_df.columns:
                input_df[col] = 0

       
        input_df = input_df[feature_columns]

       
        pred_class = model.predict(input_df)[0]
        pred_probs = model.predict_proba(input_df)[0]

       
        response = {
            "predicted_class": pred_class,
            "class_probabilities": {class_names[i]: float(pred_probs[i]) for i in range(len(class_names))}
        }

        return jsonify(response)

    except Exception as e:
        return jsonify({"error": str(e), "trace": traceback.format_exc()}), 500


if __name__ == "__main__":
    app.run(debug=True)
