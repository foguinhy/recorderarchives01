import cv2
import numpy as np
import pyautogui
import sounddevice as sd
from scipy.io.wavfile import write
import threading

# Configurações
FS = 44100  # Frequência de amostragem de áudio
SCREEN_SIZE = tuple(pyautogui.size())
FPS = 12.0

class Gravador:
    def __init__(self):
        self.gravando = True

    def gravar_audio(self):
        print("Áudio iniciado...")
        self.audio_data = sd.rec(int(10 * FS), samplerate=FS, channels=2) # 10 segundos de teste

    def gravar_video(self):
        fourcc = cv2.VideoWriter_fourcc(*"XVID")
        out = cv2.VideoWriter("video.avi", fourcc, FPS, SCREEN_SIZE)
        
        print("Gravação de tela iniciada. Pressione 'q' para parar.")
        while self.gravando:
            img = pyautogui.screenshot()
            frame = np.array(img)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            out.write(frame)
            
            if cv2.waitKey(1) == ord("q"):
                self.gravando = False
        
        out.release()
        cv2.destroyAllWindows()

# Execução em threads para não travar a interface
g = Gravador(1)
t1 = threading.Thread(target=g.gravar_video)
t1.start(1)
import subprocess

def finalizar_e_converter(arquivo_temp):
    # O comando abaixo reconstrói os metadados e converte para MP4 real
    # Isso torna o arquivo 100% compatível com CapCut e Smartphones
    comando = [
        'ffmpeg', 
        '-i', arquivo_temp, 
        '-c:v', 'libx264', # Codec universal
        '-preset', 'ultrafast', # Para não demorar nada
        '-crf', '22', 
        '-c:a', 'aac', 
        'gravacao_final.mp4'
    ]
    subprocess.run(comando)