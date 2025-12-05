import cv2
import numpy as np
from io import BytesIO
from PIL import Image


def compute_handwriting_score(image_bytes: bytes):
    """
    Compute a simple handwriting quality score based on:
    - baseline straightness
    - character/word spacing consistency
    - height consistency of contours

    Returns:
        dict: { "score": float [0-10], "category": str }
    """
    try:
        # --- 1. Load image and convert to grayscale ---
        img = Image.open(BytesIO(image_bytes)).convert("L")
        img = np.array(img)

        # Slight blur to reduce noise (page lines, etc.)
        blur = cv2.GaussianBlur(img, (5, 5), 0)

        # --- 2. Adaptive threshold for better text extraction ---
        thresh = cv2.adaptiveThreshold(
            blur,
            255,
            cv2.ADAPTIVE_THRESH_MEAN_C,
            cv2.THRESH_BINARY_INV,
            15,
            10,
        )

        # --- 3. Morphological operations to clean up ---
        kernel = np.ones((2, 2), np.uint8)
        morph = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)

        # --- 4. Find contours (approximate characters / small groups) ---
        contours, _ = cv2.findContours(
            morph, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )

        if len(contours) < 3:
            # Not enough structure to evaluate
            return {"score": 0.0, "category": "Needs Improvement"}

        # --- 5. Collect bounding boxes ---
        boxes = [cv2.boundingRect(c) for c in contours]
        # Each box: (x, y, w, h)

        # Filter out very tiny boxes (noise)
        boxes = [b for b in boxes if b[2] > 5 and b[3] > 5]

        if len(boxes) < 3:
            return {"score": 0.0, "category": "Needs Improvement"}

        # Sort by x (left to right)
        boxes = sorted(boxes, key=lambda b: b[0])

        xs = np.array([b[0] for b in boxes])
        ys = np.array([b[1] for b in boxes])
        hs = np.array([b[3] for b in boxes])

        # --- 6. Spacing consistency (difference between consecutive x's) ---
        spacings = np.diff(xs)
        if len(spacings) == 0:
            return {"score": 0.0, "category": "Needs Improvement"}

        spacing_std = float(np.std(spacings))

        # --- 7. Height consistency ---
        height_std = float(np.std(hs))

        # --- 8. Baseline straightness ---
        # Fit a line y = ax + b to the bottom of the boxes
        bottoms = ys + hs  # bottom y of each box
        # Protect against singular matrix if all xs same
        if len(np.unique(xs)) > 1:
            coeffs = np.polyfit(xs, bottoms, 1)  # degree 1 line
            a, b = coeffs
            # Predicted baseline
            baseline_pred = a * xs + b
            baseline_deviation = float(np.std(bottoms - baseline_pred))
        else:
            baseline_deviation = 50.0  # large penalty if we can't fit

        # --- 9. Convert raw metrics to partial scores (0-10) ---
        # Smaller std -> higher score. Tuned empirically.
                # Make scoring less strict (scale factors smaller)
        spacing_score = max(0.0, 10.0 - spacing_std * 0.1)
        height_score = max(0.0, 10.0 - height_std * 0.15)
        baseline_score = max(0.0, 10.0 - baseline_deviation * 0.1)


        spacing_score = min(spacing_score, 10.0)
        height_score = min(height_score, 10.0)
        baseline_score = min(baseline_score, 10.0)

        # Weighted average: adjust weights as you like
        final_score = (
            0.4 * spacing_score + 0.3 * height_score + 0.3 * baseline_score
        )
        final_score = round(float(final_score), 2)

        # --- 10. Category based on final score ---
        if final_score < 4:
            category = "Needs Improvement"
        elif final_score < 7:
            category = "Moderate"
        else:
            category = "Good"

        return {"score": final_score, "category": category}

    except Exception as e:
        return {"score": 0.0, "category": f"Error: {str(e)}"}
