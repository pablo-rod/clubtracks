import numpy as np 
import sounddevice as sd 

# Configurações do audio
sample_rate = 44100
duration = 3
frequency = 440

# Criando uma onda sonora 
time = np.linspace(
    0,
    duration,
    int(sample_rate * duration),
    endpoint=False 
)

audio = 0.15 * np.sin(2 * np.pi * frequency * time)

print("Reproduzindo audio...")

# Enviando o audio para o dispositivo padrão
sd.play(audio, sample_rate)
sd.wait()

print("Reprodução concluída")