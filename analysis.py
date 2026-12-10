from dataclasses import dataclass

import numpy as np


@dataclass
class AudioAnalysis:
    summary: str
    time: np.ndarray
    length: float
    freqs: np.ndarray
    spectra: np.ndarray


def analyze_audio(sample_rate, data):
    channelSize = data.shape[1] if len(data.shape) > 1 else len(data.shape)
    numSamples = len(data)
    channelType = None

    if channelSize == 1:
        channelType = "Mono"
    elif channelSize == 2:
        channelType = "Stereo"
    else:
        channelType = "Multichannel"

    length = len(data) / sample_rate
    time = np.arange(numSamples) / sample_rate
    fft_vals = np.fft.rfft(data, axis=0)
    freqs = np.fft.rfftfreq(len(data), d=1 / sample_rate)
    amplitudes = np.abs(fft_vals / len(data))
    amplitudes[1:-1] *= 2
    spectra = amplitudes.reshape(len(freqs), channelSize)

    summary = (
        f"Audio file is {channelType}\n"
        f"File is {length:.2f}s long\n"
        f"{numSamples} samples per channel, "
        f"{channelSize} {'channels' if channelSize > 1 else 'channel'}, "
        f"sample rate = {sample_rate} Hz"
    )

    return AudioAnalysis(
        summary=summary,
        time=time,
        length=length,
        freqs=freqs,
        spectra=spectra,
    )
