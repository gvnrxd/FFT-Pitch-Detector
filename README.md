# FFT Pitch Detector

<<<<<<< Updated upstream
A Python desktop app that uses the Fast Fourier Transform (FFT) to estimate pitch from WAV audio. It displays a waveform and a frequency spectrum, and reports the estimated frequency and nearest musical note for each channel.

## What it does today

- Opens a desktop file picker to select a mono, stereo, or multichannel WAV file.
- Prints the clip duration, sample rate, channel count, and number of samples per channel.
- Plots amplitude over time as a waveform and magnitude against frequency as an FFT spectrum, with labeled traces for each channel.
- Lets you zoom and pan to inspect individual waveform cycles and frequency peaks.
- Estimates pitch from the strongest frequency peak above 0 Hz in each channel and reports the frequency in Hz, MIDI note value, nearest musical note, and how sharp or flat it is in cents.

## Screenshots

### Waveform and frequency spectrum

![Zoomed waveform and frequency spectrum for a 440 Hz tone](docs/screenshots/waveform-and-spectrum.png)

### Detected pitch

![Terminal output showing 440.00 Hz, MIDI note 69, and A4](docs/screenshots/detected-pitch.png)

### WAV file picker

![File picker showing the included 440 Hz WAV sample](docs/screenshots/wav-file-picker.png)
=======
A Python desktop app for visualizing WAV audio and exploring how the Fast Fourier Transform (FFT) can estimate pitch. It plots a waveform and a frequency spectrum for mono, stereo, and multichannel WAV files, then reports a pitch estimate for each channel.

## What it does today

- Opens a desktop file picker for selecting a WAV file.
- Prints the clip duration, sample rate, channel count, and number of samples per channel.
- Shows two plot windows with a labeled trace for each channel. The waveform plots amplitude over time, and the frequency spectrum plots magnitude against frequency.
- Lets you zoom and pan to inspect individual waveform cycles or frequency peaks.
- Reports the strongest nonzero frequency in each channel in Hz, its MIDI note value, and the nearest note name with its offset in cents.
>>>>>>> Stashed changes

## Getting started

### Ubuntu and WSL

Clone or download the repository and open a terminal in the project folder. Install Python, virtual environment support, and Tk for the file picker and plot windows. If you're using WSL, make sure it can open Linux GUI apps.

```bash
sudo apt install python3 python3-venv python3-tk
```

Create a virtual environment and install the Python dependencies.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Start the app from the activated environment.

```bash
python3 main.py
```

### macOS

Clone or download this repository and open Terminal in the project folder.
Install Python 3.13 and Tk with [Homebrew](https://brew.sh/). Tk is used for
the file picker and plot windows.

```bash
brew install python@3.13 python-tk@3.13
python3.13 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 main.py
```

If the file picker or plot windows fail to open, run `python3 -m tkinter`
with the virtual environment active. A small test window should open.

Choose a supported WAV file in the picker. A **16-bit PCM WAV** is a good first test. Some files with a `.wav` extension use encodings that SciPy's WAV reader does not support, such as A-law.

## Try a 440 Hz tone

<<<<<<< Updated upstream
Open the included `sine-wave-440-hz.wav` sample or select another pure 440 Hz tone. Zoom in to about **10 milliseconds** on the waveform and compare two neighboring crests. They should be about **2.27 milliseconds apart**.

The frequency spectrum should peak near **440 Hz**, and the terminal should report **A4** (MIDI note **69**).

For a stereo test, use a WAV with a **440 Hz** tone on the left and an **880 Hz** tone on the right. The right waveform should cycle twice as fast, and the terminal should report **A4** on the left and **A5** on the right.
=======
Open `sine-wave-440-hz.wav` if it's included in your checkout, or select another pure 440 Hz tone.

- In the **waveform**, zoom in to about **10 milliseconds**. Neighboring crests should be about **2.27 milliseconds** apart.
- In the **frequency spectrum**, look for the tallest peak near **440 Hz**.
- In the **terminal**, expect a pitch estimate near **440 Hz**, MIDI note **69**, and **A4** with a cents offset close to zero.

For a stereo test, use a WAV with a clean **440 Hz** tone on the left and an **880 Hz** tone on the right. The right waveform should cycle twice as fast, and the terminal should report estimates near **A4** on the left and **A5** on the right.

## How pitch is estimated

NumPy computes a real FFT over the full clip for each channel. The app finds the strongest frequency bin above 0 Hz and maps it to the nearest note using **A4 = 440 Hz**. A negative cents offset means the estimate is flat, and a positive offset means it is sharp.

This method works best for a clean, steady tone. With voice, instruments, or clips containing several notes, the strongest peak can be a harmonic or a component from a different note. Each channel gets one estimate for the entire clip.
>>>>>>> Stashed changes

## Dependencies

| Package | Role |
| --- | --- |
| Tkinter | Opens the WAV file picker and supports the plot windows. |
| SciPy | Reads the sample rate and audio samples from the WAV file. |
<<<<<<< Updated upstream
| NumPy | Handles the sample arrays and builds the time axis. |
| Matplotlib | Displays the waveform and provides zoom and pan controls. |

## Next milestone

Add microphone input and use the FFT to estimate pitch in real time. The app will analyze short chunks of microphone audio and update the detected frequency and nearest musical note as you play or sing.
=======
| NumPy | Builds the time and frequency axes and computes the FFT for each channel. |
| Matplotlib | Displays the waveform and spectrum and provides zoom and pan controls. |
>>>>>>> Stashed changes
