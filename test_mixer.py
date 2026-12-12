import numpy as np
import sounddevice as sd

sample_rate = 44100
duration = 5

frequency_track_1 = 440 
frequency_track_2 = 660

volume_track_1 = 0.1
volume_track_2 = 0.7

mute_track_1 = False
mute_track_2 = False

solo_track_1 = False
solo_track_2 = False

time = np.linspace (
    0,
    duration,
    int(sample_rate * duration),
    endpoint=False
    )

track_1 = 0.15 * np.sin(
    2 * np.pi * frequency_track_1 * time
)

track_2 = 0.15 * np.sin (
    2 * np.pi * frequency_track_2 * time
)

# esse bloco de código verifica se há alguma faixa com o "Solo" ativado
solo_active = solo_track_1 or solo_track_2

#controles da primeira faixa
if (solo_active and solo_track_1) or (
    not solo_active and not mute_track_1
): 
    track_1 = track_1 * volume_track_1

else: 
    track_1 = np.zeros_like(track_1)

# controles da segunda faixa de áudio
if (solo_track_2 and solo_track_2) or (
    not solo_active and not mute_track_2
): 
    track_2 = track_2 * volume_track_2

else:
    track_2 = np.zeros_like(track_2)


# bloco que combina as faixas
mix = track_1 + track_2

#proteção contra valores fora do intervalo
mix = np.clip(mix, -1.0, 1.0)

#play
print ("Iniciando o mixer...")

sd.play(mix, sample_rate)
sd.wait()

print("reprodução concluída!")