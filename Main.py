import soundfile as sf
import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd 


def readAudioFile(nameFile: str) -> tuple[np.ndarray, int]:
    signal: np.ndarray;
    samplingRate: np.ndarray;

    signal, samplingRate = sf.read(nameFile)

    return signal, samplingRate


def convertMonoChannel(signal: np.ndarray) -> np.ndarray:
    if(signal.ndim > 1):
        signal = signal[:, 0]

    return signal


def splitAudio(startSecond: float, endSecond: float, samplingRate: int, signal: np.ndarray) -> tuple[int, int]:

    totalSeconds = len(signal) / samplingRate

    if endSecond > totalSeconds:
        endSecond = totalSeconds

    if startSecond == 0 and endSecond == 0:
        return 0, len(signal)

    startIdx = int(startSecond * samplingRate)
    endIdx = int(endSecond * samplingRate)

    return startIdx, endIdx


def drawWaveForm(signal: np.ndarray, samplingRate : int, startSecond : int, endSecond : float) :
    plt.figure(1)
    Ox: np.ndarray = np.arange(len(signal)) / samplingRate
    plt.plot(Ox[startSecond : endSecond], signal[startSecond : endSecond])
    plt.title("Waveform")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")

def fastFourierTransform(signal: np.ndarray, samplingRate : int, startSecond : int, endSecond : int) -> tuple[np.ndarray, np.ndarray]:
    # fft : np.ndarray = np.fft.fft(signal[startSecond : endSecond])
    segment = signal[startSecond: endSecond]

    window = np.hamming(len(segment))

    segment_windowed = segment * window

    fft = np.fft.fft(segment_windowed)
    frequency = np.fft.fftfreq(len(signal[startSecond : endSecond]), 1/samplingRate)

    return fft, frequency

def signalFilter(fft: np.ndarray , frequency: np.ndarray, lowerLimit : float, upperLimit: float) -> np.ndarray:
    for i in range(len(frequency)):
        if abs(frequency[i]) < lowerLimit or abs(frequency[i]) > upperLimit:
            fft[i] = 0

    return fft

def hammingWindow(x: float) -> float:

    return 0.54 - 0.46 * np.cos(2 * np.pi * x)
def signalFilterWindowMethod(fft: np.ndarray, frequency: np.ndarray, lowerLimit: float, upperLimit: float, transition: float = 500) -> np.ndarray:


    for i in range(len(frequency)):

        f: float = abs(frequency[i])
        gain: float 

        if lowerLimit <= f <= upperLimit:
            gain = 1.0

        elif f <= lowerLimit - transition or f >= upperLimit + transition:
            gain = 0.0

        elif f < lowerLimit:

            x = (f - (lowerLimit - transition)) / transition  
            x = np.clip(x, 0, 1)

            gain = hammingWindow(x)

        else:

            x: float = (f - upperLimit) / transition  
            x = np.clip(x, 0, 1)

            gain = hammingWindow(x)
        fft[i] *= gain

    return fft

def lowpassFilter(fft: np.ndarray , frequency: np.ndarray, lowerLimit : float) -> np.ndarray:
    for i in range(len(frequency)):
        if abs(frequency[i]) > lowerLimit :
            fft[i] = 0

    return fft

def lowpassFilterWindowMethod(fft: np.ndarray, frequency: np.ndarray,lowerLimit: float, transition: float = 500) -> np.ndarray:


    for i in range(len(frequency)):
        f: float = abs(frequency[i])
        gain: float

        if f >= lowerLimit + transition:
            gain = 0

        elif f < lowerLimit:
            gain = 1 
        
        else:

            x: float = (f - lowerLimit) / transition
            x = np.clip(x, 0, 1)

            gain = hammingWindow(x)
        
        fft[i] *= gain


    return fft 


def highpassFilter(fft: np.ndarray , frequency: np.ndarray, upperLimit : float) -> np.ndarray:
    for i in range(len(frequency)):
        if abs(frequency[i]) < upperLimit :
            fft[i] = 0

    return fft

def highpassFilterWindowMethod(fft: np.ndarray, frequency: np.ndarray, upperLimit: float, transition: float = 500) -> np.ndarray:

    for i in range(len(frequency)):

        f: float = abs(frequency[i])
        gain: float 

        if(f <= upperLimit - transition ):
            gain = 0

        elif(f > upperLimit):
            gain = 1

        else:
            x: float = (f - upperLimit) / transition
            x = np.clip(x, 0, 1)
            gain = hammingWindow(x)

        fft[i] *= gain
    return fft       

# def echoEffect(coefficient: float, signal: np.ndarray) -> np.ndarray:
#     for i in range(len(signal)):
#         if i == 0:
#             continue
#         signal[i] = signal[i] + coefficient * signal[i-1]

#     return signal

def echoEffect(signal : np.ndarray, sr : int, delay_sec: float=0.3, decay: float=0.5) -> np.ndarray:
    delay = int(delay_sec * sr)
    output = np.copy(signal)

    for i in range(delay, len(signal)):
        output[i] += decay * signal[i - delay]

    return output

def smothEffect(signal : np.ndarray, coefficien: int) -> np.ndarray:

    output = signal.copy()

    for i in range(coefficien, len(signal)):
        output[i] = np.mean(signal[i-(coefficien-1):i+1])

    return output

def drawFFT(fft: np.ndarray, frequency : np.ndarray):
    plt.figure(2)
    plt.plot(frequency[:len(frequency)//2], np.abs(fft[:len(fft)//2]))

    plt.title("Spectrum")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")

def drawFFTFilter(fft: np.ndarray, frequency : np.ndarray):
    plt.figure(3)
    plt.plot(frequency[:len(frequency)//2], np.abs(fft[:len(fft)//2]))

    plt.title("Spectrum Filter")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")


def increaseVolume(time: float, signal: np.ndarray) -> np.ndarray:
    return signal * time

def runSignal(signal : np.ndarray, samplingRate : int):
    sd.play(signal, samplingRate)
    # sd.wait()


if __name__ == "__main__":

    signal: np.ndarray
    samplingRate: int

    # signal, samplingRate = readAudioFile("Newjeans (뉴진스) - OMG Guitar cover.wav")
    signal, samplingRate = readAudioFile("Noise.wav")

    # signal = increaseVolume(2, signal)
    

    signal = convertMonoChannel(signal)

    startSecond : float
    endSecond : float 
    
    startSecond, endSecond = splitAudio(0, 0, samplingRate, signal)

    drawWaveForm(signal, samplingRate, startSecond, endSecond)

    fft : np.ndarray
    frequency : np.ndarray
    fft, frequency = fastFourierTransform(signal, samplingRate, startSecond, endSecond)
    drawFFT(fft, frequency)

    # fftFilter = signalFilter(fft, frequency, 0, 1000)
    # fftFilter = lowpassFilter(fft, frequency, 1000)
    # fftFilter = highpassFilter(fft, frequency, 20000)

    fftFilter = signalFilterWindowMethod(fft, frequency, 0, 1000, 500)
    # fftFilter = lowpassFilterWindowMethod(fft, frequency, 1000, 500)
    # fftFilter = highpassFilterWindowMethod(fft, frequency, 2000, 500)


    drawFFTFilter(fftFilter, frequency)

    signalF = np.real((np.fft.ifft(fftFilter)))

    # signalFilter = echoEffect(signalFilter, samplingRate, 0.3, 0.5)
    signalF = smothEffect(signalF, 10)
    signalF = increaseVolume(2, signalF)
    runSignal(signalF, samplingRate)

    plt.show()

    





