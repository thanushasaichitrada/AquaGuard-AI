from huggingface_hub import hf_hub_download
import onnxruntime as ort
import cv2
import numpy as np


# --------------------------------
# LOAD MODEL
# --------------------------------

repo_id = "PINGEcosystem/gv-yolo26"

model_path = hf_hub_download(
    repo_id=repo_id,
    filename="weights.onnx"
)

session = ort.InferenceSession(
    model_path,
    providers=["CPUExecutionProvider"]
)

input_name = session.get_inputs()[0].name


# --------------------------------
# DETECTION FUNCTION
# --------------------------------

def detect_sonar(image_path, output_path="detected_sonar.jpg"):

    # Load image
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    original = image.copy()

    original_height, original_width = image.shape[:2]

    # --------------------------------
    # PREPROCESS
    # --------------------------------

    image_rgb = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB
    )

    resized = cv2.resize(
        image_rgb,
        (640, 640)
    )

    normalized = (
        resized.astype(np.float32) / 255.0
    )

    input_tensor = np.transpose(
        normalized,
        (2, 0, 1)
    )

    input_tensor = np.expand_dims(
        input_tensor,
        axis=0
    )


    # --------------------------------
    # AI INFERENCE
    # --------------------------------

    outputs = session.run(
        None,
        {
            input_name: input_tensor
        }
    )

    predictions = outputs[0][0]


    # --------------------------------
    # FILTER DETECTIONS
    # --------------------------------

    confidence_threshold = 0.20

    detections = []

    for prediction in predictions:

        x1, y1, x2, y2, confidence, class_id = prediction

        if confidence >= confidence_threshold:

            # Convert 640x640 coordinates
            # to original image coordinates

            x1 = int(
                x1 * original_width / 640
            )

            y1 = int(
                y1 * original_height / 640
            )

            x2 = int(
                x2 * original_width / 640
            )

            y2 = int(
                y2 * original_height / 640
            )

            detections.append({
                "class": "Derelict Fishing Gear / Crab Pot",
                "confidence": float(confidence),
                "box": (x1, y1, x2, y2)
            })


    # --------------------------------
    # DRAW DETECTIONS
    # --------------------------------

    for detection in detections:

        x1, y1, x2, y2 = detection["box"]

        confidence = detection["confidence"]

        label = (
            f"Crab Pot "
            f"{confidence * 100:.1f}%"
        )

        # Bounding box
        cv2.rectangle(
            original,
            (x1, y1),
            (x2, y2),
            (0, 0, 255),
            3
        )

        # Label background
        cv2.rectangle(
            original,
            (x1, max(0, y1 - 35)),
            (x2, y1),
            (0, 0, 255),
            -1
        )

        # Label
        cv2.putText(
            original,
            label,
            (x1 + 5, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )


    # --------------------------------
    # SAVE IMAGE
    # --------------------------------

    cv2.imwrite(
        output_path,
        original
    )


    return detections