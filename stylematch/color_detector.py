import cv2
import numpy as np


def detect_color(image_path):

    image = cv2.imread(image_path)

    if image is None:
        return "Unknown"

    # Resize image
    image = cv2.resize(image, (300, 300))

    # Convert BGR to RGB
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Calculate average color
    average_color = image.mean(axis=0).mean(axis=0)

    red = average_color[0]
    green = average_color[1]
    blue = average_color[2]

    # -------------------------
    # White
    # -------------------------

    if red > 210 and green > 210 and blue > 210:
        return "White"

    # -------------------------
    # Black
    # -------------------------

    elif red < 50 and green < 50 and blue < 50:
        return "Black"

    # -------------------------
    # Grey
    # -------------------------

    elif abs(red-green) < 15 and abs(green-blue) < 15:
        return "Grey"

    # -------------------------
    # Blue
    # -------------------------

    elif blue > red and blue > green:
        return "Blue"

    # -------------------------
    # Green
    # -------------------------

    elif green > red and green > blue:
        return "Green"

    # -------------------------
    # Red
    # -------------------------

    elif red > green and red > blue:
        return "Red"

    # -------------------------
    # Yellow
    # -------------------------

    elif red > 170 and green > 170 and blue < 100:
        return "Yellow"

    # -------------------------
    # Brown
    # -------------------------

    elif red > 120 and green > 70 and blue < 70:
        return "Brown"

    # -------------------------
    # Pink
    # -------------------------

    elif red > 180 and blue > 150:
        return "Pink"

    # -------------------------
    # Purple
    # -------------------------

    elif red > 120 and blue > 120:
        return "Purple"

    return "Unknown"