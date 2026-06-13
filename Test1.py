import numpy as np
import soundfile as sf
import matplotlib.pyplot as plt

audio, sample_rate = sf.read("Guitar.wav")

if audio.ndim > 1:
    audio = audio[:, 0]

print("Sample Rate:", sample_rate)
print("Number of Samples:", len(audio))

fft_result = np.fft.fft(audio)

magnitude = np.abs(fft_result)

freqs = np.fft.fftfreq(len(audio), d=1/sample_rate)

half = len(freqs) // 2

freqs = freqs[:half]
magnitude = magnitude[:half]

# Vẽ phổ

mask = freqs <= 2000

plt.figure(figsize=(12,6))
plt.plot(freqs[mask], magnitude[mask])

plt.title("Guitar Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.grid(True)

plt.show()