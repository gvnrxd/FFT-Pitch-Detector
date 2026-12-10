import sys
from pathlib import Path

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from scipy.io import wavfile

from analysis import analyze_audio
from graphing import plot_waveform

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("FFT Pitch Detector")
window.resize(480, 240)

status = QLabel("Open a WAV file to get started.")
open_button = QPushButton("Open WAV")


def open_wav():
    path, _ = QFileDialog.getOpenFileName(
        window, "Open audio file", "", "WAV files (*.wav)"
    )
    if not path:
        return

    sample_rate, data = wavfile.read(path)
    result = analyze_audio(sample_rate, data)

    status.setText(f"Selected: {Path(path).name}\n{result.summary}")
    plot_waveform(waveform_ax, result.time, data, result.length)
    canvas.draw_idle()

    plot_waveform(
        ax=waveform_ax,
        time=result.time,
        data=data,
        length=result.length,
    )


open_button.clicked.connect(open_wav)

layout = QVBoxLayout(window)
layout.addWidget(open_button)
layout.addWidget(status)

figure = Figure(layout="constrained")
waveform_ax = figure.add_subplot(111)
canvas = FigureCanvasQTAgg(figure)
layout.addWidget(canvas)

window.show()
sys.exit(app.exec())
