from src.club_tracks.audio.engine import AudioEngine

engine = AudioEngine()

track_1 = engine.load_track("piano.wav")
track_2 = engine.load_track("pad.wav")

print("Club Tracks")
print("Faixas carregadas:", len(engine.tracks))
print("Sample rate:", engine.sample_rate)
print("Índice da faixa 1:", track_1)
print("Índice da faixa 2:", track_2)