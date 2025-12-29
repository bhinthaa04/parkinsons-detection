from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

app = Flask(__name__)
CORS(app)

def predict_stage(confidence):
    if confidence < 65:
        return "Early Stage"
    elif confidence < 80:
        return "Mid Stage"
    else:
        return "Advanced Stage"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    confidence = float(data["confidence"])
    result = data["result"]

    stage = predict_stage(confidence)

    return jsonify({
        "result": result,
        "confidence": confidence,
        "stage": stage
    })

@app.route("/download-report", methods=["POST"])
def download_report():
    data = request.json

    result = data["result"]
    confidence = data["confidence"]
    stage = data["stage"]

    file_path = "/content/parkinson_report.pdf"

    doc = SimpleDocTemplate(file_path)
    styles = getSampleStyleSheet()

    content = [
        Paragraph("<b>Parkinson’s Disease Detection Report</b>", styles["Title"]),
        Paragraph(f"<b>Result:</b> {result}", styles["Normal"]),
        Paragraph(f"<b>Confidence:</b> {confidence:.2f}%", styles["Normal"]),
        Paragraph(f"<b>Stage:</b> {stage}", styles["Normal"]),
    ]

    doc.build(content)

    return send_file(file_path, as_attachment=True)

if __name__ == "__main__":
    app.run(port=5000)
