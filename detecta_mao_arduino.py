import cv2
import serial
import mediapipe as mp
import time
from math import hypot


try:
    arduino = serial.Serial('COM8', 9600, timeout=1)
    time.sleep(2)  # Wait for the connection to establish
    print("Arduino conectado.")
except serial.SerialException as e:
    print(f"Erro ao conectar com o Arduino: {e}")
    exit()

# --- MediaPipe setup ---
mp_maos = mp.solutions.hands
mp_desenho = mp.solutions.drawing_utils
maos = mp_maos.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)

# --- Camera setup ---
resolucao_x = 1280
resolucao_y = 720
camera = cv2.VideoCapture(0)
camera.set(cv2.CAP_PROP_FRAME_WIDTH, resolucao_x)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, resolucao_y)

# --- Variables ---
text_mao = ''
comando = ''

def get_distance(ponto1, ponto2):
    """Calculates the Euclidean distance between two points."""
    return hypot(ponto1[0] - ponto2[0], ponto1[1] - ponto2[1])


while True:
    sucesso, img = camera.read()
    if not sucesso:
        continue

    img = cv2.flip(img, 1)

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    resultado = maos.process(img_rgb)

    if resultado.multi_hand_landmarks:
        for marcacoes_maos in resultado.multi_hand_landmarks:
            mp_desenho.draw_landmarks(img, marcacoes_maos, mp_maos.HAND_CONNECTIONS)

            # Get coordinates for thumb tip (4) and pinky tip (20)
            ponto_central = (int(marcacoes_maos.landmark[9].x * resolucao_x),
                             int(marcacoes_maos.landmark[9].y * resolucao_y))

            # Divide a tela em 3 regiões
            terco_esquerda = resolucao_x // 3
            terco_direita = 2 * resolucao_x // 3

            if ponto_central[0] < terco_esquerda:
                text_mao = "Esquerda"
                comando = b'E'
            elif ponto_central[0] > terco_direita- 1:
                text_mao = "Direita"
                comando = b'D'
            else:
                text_mao = "Centro"
                comando = b'C'

            # Mostra na tela
            cv2.putText(img, f'Posicao: {text_mao}', (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

            arduino.write(comando)
            print(f"Mao na {text_mao}, enviado: {comando}")

    cv2.imshow("Controle de LED com a mao", img)
    tecla = cv2.waitKey(1)
    if tecla == 27:
        break

# --- Cleanup ---
arduino.close()
camera.release()
cv2.destroyAllWindows()