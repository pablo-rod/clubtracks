import numpy as np
import sounddevice as sd
import soundfile as sf

sample_rate = 44100
duration = 60

#Sinais de teste
time = np.linspace (
    0,
    duration,
    int(sample_rate * duration),
    endpoint=False
)

track_1 = 0.2 * np.sin(2 * np.pi * 440 * time)
track_2 = 0.2 * np.sin(2 * np.pi * 660 * time)

#Salvando os sinais em wav
sf.write("piano.wav", track_1, sample_rate)
sf.write("pad.wav", track_2, sample_rate)

print("Arquivos WAV criados")

# carregando os arquivos do disco
audio_1, sr_1 = sf.read("piano.wav")
audio_2, sr_2 = sf.read("pad.wav")

#Verificando as propriedades
print("Faixa 1:", audio_1.shape, sr_1)
print("Faixa 2:", audio_2.shape, sr_2)

#Checando a compatibilidade
if sr_1 != sr_2:
    raise ValueError ("As faixas possuem sample rates diferentes.")

if audio_1.shape != audio_2.shape:
    raise ValueError("As faixas possuem formatos ou durações diferentes.")

#Mix
mix = audio_1 + audio_2

#Limitando o sinal
mix = np.clip(mix, -1.0, 1.0)

#play
print("Reproduzindo arquivos WAV...")

sd.play(mix, sr_1)
sd.wait()

print("Concluído")