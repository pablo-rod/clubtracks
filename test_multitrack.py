import numpy as np
import sounddevice as sd 

sample_rate = 44100
duration = 5

frequency_track_1 = 440
frequency_track_2 = 660

time = np.linspace(
    0,
    duration, 
    int(sample_rate * duration),
    endpoint=False
)

track_1 = 0.15 * np.sin (2 * np.pi * frequency_track_1 * time)
track_2 = 0.15 * np.sin (2 * np.pi * frequency_track_2 * time)

# Função para combinar as faixas
mix = track_1 + track_2

#Função para reproduzir as faixas simultaneamente 
print ("Reproduzindo faixas simultaneamente")

sd.play(mix, sample_rate)
sd.wait()

print("Reprodução concluída")