import whisper

model = whisper.load_model("base")
audio = whisper.load_audio("marathix.m4a")
audio = whisper.pad_or_trim(audio)
mel = whisper.log_mel_spectrogram(audio).to(model.device)

_, probs = model.detect_language(mel)
print("Detected Language:", max(probs, key=probs.get))
