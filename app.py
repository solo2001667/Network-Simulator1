from flask import Flask, render_template, request, jsonify
import numpy as np
import joblib

app = Flask(__name__)

# تحميل النموذج و Scalers
model = joblib.load("rf_model.pkl")
scaler_X = joblib.load("scaler_X.pkl")
scaler_y = joblib.load("scaler_y.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    # ترتيب المدخلات 16 ميزة كما تم التدريب
    features = np.array([[float(data[f]) for f in [
        "latitude","longitude",
        "movingSpeed","compassDirection",
        "mobility_walking","mobility_driving",
        "trajectory_ACW","trajectory_CW",
        "abstractSignalStr","lte_rssi","lte_rsrp","lte_rsrq","lte_rssnr",
        "nr_ssRsrp","nr_ssRsrq","nr_ssSinr"
    ]]])

    # تحويل الميزات
    X_scaled = scaler_X.transform(features)

    # التنبؤ بالقيمة المطبّعة
    y_scaled_pred = model.predict(X_scaled)

    # إرجاع القيمة الحقيقية
    throughput = scaler_y.inverse_transform(y_scaled_pred.reshape(-1,1))[0,0]

    return jsonify({"throughput": float(throughput)})

if __name__ == "__main__":
    app.run(debug=True)
