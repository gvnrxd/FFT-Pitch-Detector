import math
from tkinter import filedialog

import matplotlib.pyplot as plt
import numpy as np
from scipy.io import wavfile

# import sounddevice as sd


wav_fname = filedialog.askopenfilename(filetypes=[("WAV files", "*.wav")])

samplerate, data = wavfile.read(wav_fname)
mono = None
channelSize = data.shape[1] if len(data.shape) > 1 else len(data.shape)
numSamples = len(data)

if channelSize == 1:
    print("Audio file is Mono")
elif channelSize == 2:
    print("Audio file is Stereo")
else:
    print("Multichannel")


length = numSamples / samplerate
print(f"File is {length:.2f}s long")


print(
    f"{numSamples} samples per channel, {channelSize} {'channels' if channelSize > 1 else 'channel'}, Sample rate = {samplerate}"
)

time = np.arange(numSamples) / samplerate

plt.figure("Amplitude vs. Time Graph (Waveform)")
if channelSize == 1:
    plt.plot(time, data, label="Mono")
elif channelSize == 2:
    plt.plot(time, data[:, 0], label="Left channel")
    plt.plot(time, data[:, 1], label="Right channel")
else:
    for channel in range(channelSize):
        plt.plot(time, data[:, channel], label={f"Channel: {channel}"})

plt.xlabel("Time [s]")
plt.ylabel("Amplitude")
plt.tight_layout(pad=1.5, rect=(0.05, 0, 0.95, 1))
plt.xlim(0, length)
plt.legend()

fft_vals = np.fft.rfft(data, axis=0)
freqs = np.fft.rfftfreq(len(data), d=1 / samplerate)
amplitudes = np.abs(fft_vals) / len(data)
amplitudes[1:-1] *= 2

plt.figure("Frequency Spectrum")
if channelSize == 1:
    labels = ["Mono"]
elif channelSize == 2:
    labels = ["Left channel", "Right channel"]
else:
    labels = [f"Channel {channel}" for channel in range(channelSize)]

spectra = amplitudes.reshape(len(freqs), channelSize)

for channel, label in enumerate(labels):
    plt.plot(freqs, spectra[:, channel], label=label)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.tight_layout(pad=1.5, rect=(0.05, 0, 0.95, 1))
plt.legend()

note_names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
peak_indices = amplitudes[1:].argmax(axis=0) + 1

for channel, peak_index in enumerate(np.atleast_1d(peak_indices)):
    peak_frequency = freqs[peak_index]
    midi_note = 69 + 12 * math.log2(peak_frequency / 440)
    nearest_midi = round(midi_note)
    cents = 100 * (midi_note - nearest_midi)
    note = note_names[nearest_midi % 12]
    octave = nearest_midi // 12 - 1

    print(f"\nChannel {channel}")
    print(f"Pitch frequency: {peak_frequency:.2f} Hz")
    print(f"MIDI note: {midi_note:.2f}")
    print(f"Detected note: {note}{octave} ({cents:+.1f} cents)")

plt.show()
