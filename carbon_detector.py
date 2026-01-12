import pyautogui
import cv2
import numpy as np
import time

ROTATION_STEPS = 36
ROTATION_DELAY = 0.2
MIN_AREA = 300

print("Iniciando bot en 2 segundos...")
time.sleep(2)

pyautogui.keyDown("shift")  # siempre agachado

try:
    while True:
        for _ in range(ROTATION_STEPS):

            screenshot = pyautogui.screenshot()
            frame = np.array(screenshot)

            gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
            edges = cv2.Canny(gray, 80, 200)

            contours, _ = cv2.findContours(
                edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
            )

            for cnt in contours:
                area = cv2.contourArea(cnt)
                if area < MIN_AREA:
                    continue

                x, y, w, h = cv2.boundingRect(cnt)
                roi = frame[y:y+h, x:x+w]

                avg_color = np.mean(roi, axis=(0, 1))

                # marron oscuro aproximado
                if avg_color[0] < 130 and avg_color[1] < 130:
                    print("Bloque sospechoso detectado 👀")

                    pyautogui.moveTo(
                        x + w // 2,
                        y + h // 2,
                        duration=0.1
                    )

                    pyautogui.mouseDown()
                    time.sleep(2.5)
                    pyautogui.mouseUp()
                    break

            pyautogui.moveRel(50, 0, duration=0.1)
            time.sleep(ROTATION_DELAY)

except KeyboardInterrupt:
    print("Bot detenido")
    pyautogui.keyUp("shift")
