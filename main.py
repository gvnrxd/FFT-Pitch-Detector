import math
import subprocess
from pathlib import Path
from tkinter import filedialog

import matplotlib.pyplot as plt
import numpy as np

# import sounddevice as sd
from scipy.io import wavfile

# Recording test
rec_choice = input("Do you want to record an audio? (Yes (y) / No( n)): ").lower()
if (rec_choice) == "y":
    fs_rec = 44_100
    rec_seconds = 5
    frame_count = fs_rec * rec_seconds
    audio_dir = Path("audio")
    audio_dir.mkdir(exist_ok=True)

    print("Recording...", flush=True)
    capture = subprocess.run(
        [
            "timeout",
            "--foreground",
            "--kill-after=2s",
            "6s",
            "parec",
            "--device=RDPSource",
            "--raw",
            "--format=s16le",
            f"--rate={fs_rec}",
            "--channels=1",
        ],
        stdout=subprocess.PIPE,
        check=False,
    )
    if capture.returncode not in (0, 124):
        capture.check_returncode()

    if not capture.stdout:
        raise RuntimeError("No microphone audio was captured.")

    samples = np.frombuffer(capture.stdout, dtype="<i2")
    print(f"Captured {samples.size:,} samples ({samples.size / 44_100:.2f} seconds)")

    # Exit status 124 is expected when timeout stops parec.
    if capture.returncode != 124:
        capture.check_returncode()

    if len(capture.stdout) < frame_count * 2:
        raise RuntimeError("The microphone returned fewer than five seconds of audio.")

    recording = np.frombuffer(capture.stdout, dtype="<i2", count=frame_count)
    wavfile.write(audio_dir / "recording.wav", fs_rec, recording)
    print("Done recording! Saved recording.wav")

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

    print(f"Complex coefficient for 440Hz: {fft_vals[220]}")
    print(f"Magnitude of ^ coefficient: {abs(fft_vals[220])}")

plt.show()
