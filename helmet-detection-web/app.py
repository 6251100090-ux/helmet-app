from flask import Flask, render_template, request, send_file
from ultralytics import YOLO
import cv2
import uuid
import os

app = Flask(__name__)

# Load model YOLO
model = YOLO("best.pt")

OUTPUT_FOLDER = "static/output"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

# ================== DETECT IMAGE ==================
@app.route("/detect_image", methods=["POST"])
def detect_image():
    file = request.files["image"]

    img_path = f"{OUTPUT_FOLDER}/{uuid.uuid4()}.jpg"
    file.save(img_path)

    results = model(img_path)
    
    # Lưu file kết quả đúng thư mục
    results[0].save(filename=img_path)

    return send_file(img_path, mimetype="image/jpeg")

# ================== DETECT VIDEO ==================
@app.route("/detect_video", methods=["POST"])
def detect_video():
    file = request.files["video"]

    input_path = f"{OUTPUT_FOLDER}/{uuid.uuid4()}.mp4"
    output_path = f"{OUTPUT_FOLDER}/{uuid.uuid4()}_out.mp4"

    file.save(input_path)

    cap = cv2.VideoCapture(input_path)
    width = int(cap.get(3))
    height = int(cap.get(4))
    fps = cap.get(cv2.CAP_PROP_FPS) or 20

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)[0]
        annotated = results.plot()
        out.write(annotated)

    cap.release()
    out.release()

    return send_file(output_path, mimetype="video/mp4")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
