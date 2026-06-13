import soundfile as sf
import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd 

signal, samplingRate = sf.read("Guitar.wav")

signal = signal * 5
# sd.play(signal, samplingRate)
# sd.wait()

if signal.ndim > 1:
    signal = signal[:, 0]

N = 1024 
start = 0
end = samplingRate // 2
# Waveform
# t = np.arange(N) / samplingRate
t = np.arange(len(signal)) / samplingRate
plt.figure(figsize=(10,4))
# plt.plot(t, signal)
plt.plot(t[start : end], signal[start : end])
plt.title("Waveform")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")

# Spectrums
fft_result = np.fft.fft(signal)
freqs = np.fft.fftfreq(len(signal), 1/samplingRate)

# for i in range(len(freqs)):
#     if abs(freqs[i]) < 400:
#         fft_result[i] = 0

filtered_signal = np.real(np.fft.ifft(fft_result))

# fft_noise = np.fft.fft(signal[start : end])
# freqs = np.fft.fftfreq(len(signal[start : end]), 1/samplingRate)


# plt.figure(figsize=(10,4))
# plt.plot(freqs[:len(signal[start : end])// 2], np.abs(fft_noise[:len(signal[start : end]) // 2]))
plt.plot(freqs[:N], np.abs(fft_result[:N]))

plt.title("Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.show()

sd.play(filtered_signal, samplingRate)
sd.wait()

