
import time

from src.club_tracks.audio.engine import AudioEngine


engine = AudioEngine()

# Carrega as faixas
engine.load_track("piano.wav")
engine.load_track("pad.wav")

print("Club Tracks")
print("Faixas carregadas:", len(engine.tracks))
print("Iniciando reprodução...")

try:
    # Inicia o player
    engine.play()

    # Aguarda o término da reprodução
    while engine.is_playing:
        time.sleep(0.1)

    print("Reprodução finalizada.")

except KeyboardInterrupt:
    print("Reprodução interrompida pelo usuário.")

finally:
    engine.close()
    print("Audio Engine encerrado.")
