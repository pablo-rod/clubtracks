import numpy as np
import sounddevice as sd
import soundfile as sf
import msvcrt
import time

# Carregando os arquivos
track_1, sr_1 = sf.read("piano.wav")
track_2, sr_2 = sf.read("pad.wav")

# Verificando se as faixas são em stereo
def to_stereo(audio):
    if audio.ndim == 1:
        audio = np.column_stack((audio, audio))
    elif audio.shape[1] == 1:
        audio = np.repeat(audio, 2, axis=1)
    
    return audio

track_1 = to_stereo(track_1)
track_2 = to_stereo(track_2)

#Validando a compatibilidade 
if sr_1 != sr_2:
    raise ValueError("Sample rates diferentes.")

if len(track_1) != len(track_2):
    raise ValueError("As faixas precisam ter a mesma duração.")

sample_rate = sr_1
total_frames = len(track_1)

# Estado do mixer
state = {
    "volume_1": 0.7,
    "volume_2": 0.7,
    "mute_1": False,
    "mute_2": False,
    "solo_1": False,
    "solo_2": False,
    "finished": False
}

# Cursor de reprodução
cursor = 0

#Callback de audio
def audio_callback(outdata, frames, time_info, status):
    global cursor

    if status:
        print(status)

    remaining = total_frames - cursor
    count = min(frames, remaining)

    if count <= 0:
        outdata.fill(0)
        state["finished"] = True
        raise sd.CallbackStop

    end = cursor + count

    audio_1 = track_1[cursor:end]
    audio_2 = track_2[cursor:end]

    # Verificando se existe alguma faixa em Solo
    solo_active = state["solo_1"] or state["solo_2"]

    # Controle da faixa 1
    if (solo_active and state["solo_1"]) or (
        not solo_active and not state["mute_1"]
    ):
        audio_1 = audio_1 * state["volume_1"]
    else:
        audio_1 = np.zeros_like(audio_1)

    # Controle da faixa 2
    if (solo_active and state["solo_2"]) or (
        not solo_active and not state["mute_2"]
    ):
        audio_2 = audio_2 * state["volume_2"]
    else:
        audio_2 = np.zeros_like(audio_2)

    # Mixagem
    mix = audio_1 + audio_2

    # Proteção contra clipping
    mix = np.clip(mix, -1.0, 1.0)

    #Preenchendo a saída
    outdata[:count] = mix

    if count < frames:
        outdata[count:] = 0

    cursor = end 

    if cursor >= total_frames:
        state["Finished"] =  True
        raise sd.CallbackStop


# 7. Inicializando o player
print("\n=== CLUB TRACKS PLAYER ===")
print("1/2: Volume faixa 1")
print("3/4: Volume faixa 2")
print("M: Mute faixa 1")
print("N: Mute faixa 2")
print("S: Solo faixa 1")
print("D: Solo faixa 2")
print("Q: Sair\n")

with sd.OutputStream(
    samplerate = sample_rate,
    channels = 2,
    dtype = "float32",
    callback = audio_callback,
    blocksize = 512
):

 while not state["finished"]:
        if msvcrt.kbhit():
            key = msvcrt.getch().decode(
                "utf-8", errors="ignore"
            ).lower()

            if key == "1":
                state["volume_1"] = min(
                    1.0, state["volume_1"] + 0.1
                )

            elif key == "2":
                state["volume_1"] = max(
                    0.0, state["volume_1"] - 0.1
                )

            elif key == "3":
                state["volume_2"] = min(
                    1.0, state["volume_2"] + 0.1
                )

            elif key == "4":
                state["volume_2"] = max(
                    0.0, state["volume_2"] - 0.1
                )

            elif key == "m":
                state["mute_1"] = not state["mute_1"]

            elif key == "n":
                state["mute_2"] = not state["mute_2"]

            elif key == "s":
                state["solo_1"] = not state["solo_1"]

            elif key == "d":
                state["solo_2"] = not state["solo_2"]

            elif key == "q":
                break

            print(
                f"\nTrack 1: {state['volume_1']:.1f} "
                f"| Mute: {state['mute_1']}"
            )
            print(
                f"Track 2: {state['volume_2']:.1f} "
                f"| Mute: {state['mute_2']}"
            )

        time.sleep(0.01)

print("Player encerrado.")