import pyautogui
import pygetwindow as gw
import time

# ===== CONFIG =====
blocks = 133
blocks_per_second = 4
move_time = blocks / blocks_per_second
window_name = "Lunar Client 1.20.6 (v2.21.23-2602)"
# ==================

def lunar_activo():
    ventana = gw.getActiveWindow()
    if ventana is None:
        return False
    return window_name.lower() in ventana.title.lower()

print("Buscando Lunar Client...")
time.sleep(2)

ventanas = gw.getWindowsWithTitle(window_name)
if not ventanas:
    print("Lunar Client no esta abierto")
    exit()

mc = ventanas[0]
mc.activate()
time.sleep(1)

print("Iniciando en 3...")
time.sleep(3)

print("Macro infinito activo (Ctrl + C para detener)")

pyautogui.mouseDown(button="left")
print("\nCultivo detectado :D")
try:
    while True:
        if not lunar_activo():
            time.sleep(0.2)
            continue

        # IZQUIERDA - recorrido completo
        pyautogui.keyDown("a")
        time.sleep(move_time)
        pyautogui.keyUp("a")

        time.sleep(0.2)

        # DERECHA - recorrido completo
        pyautogui.keyDown("d")
        time.sleep(move_time)
        pyautogui.keyUp("d")

        time.sleep(0.2)

except KeyboardInterrupt:
    pyautogui.keyUp("a")
    pyautogui.keyUp("d")
    pyautogui.mouseUp(button="left")
    print("\nMacro detenido correctamente")
