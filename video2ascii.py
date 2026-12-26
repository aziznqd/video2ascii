import cv2
import numpy as np
import os
import time

symbols = " .:-=+*#%"

def convert_to_ascii(frame):
    height, width, _ = frame.shape

    square_size = 1
    brightness_grid = []

    for y in range(0, height, square_size):
        row = []

        for x in range(0, width, square_size):
            square = frame[y:y+square_size, x:x+square_size]

            brightness = (
                0.299 * square[:, :, 0] +
                0.587 * square[:, :, 1] +
                0.114 * square[:, :, 2]
            ).mean()
            row.append(brightness)

        brightness_grid.append(row)

    ascii_image = []

    for row in brightness_grid:
        image_row = []

        for brightness in row:
            index = int(brightness / 256 * len(symbols))
            index = min(index, len(symbols) - 1)

            image_row.append(symbols[index])

        ascii_image.append("".join(image_row))

    return "\n".join(ascii_image)

cap = cv2.VideoCapture("video.mp4")

fps = cap.get(cv2.CAP_PROP_FPS)

delay = 1 / fps if fps > 0 else 1 / 30

while cap.isOpened():
    success, frame = cap.read()

    if not success:
        break

    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) / 8)
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) / 8)

    frame = cv2.resize(frame, (width, height))

    ascii_frame = convert_to_ascii(frame)

    os.system("clear")

    print(ascii_frame)

    time.sleep(delay)

cap.release()