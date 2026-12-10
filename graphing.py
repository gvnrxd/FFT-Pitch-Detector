import matplotlib.pyplot as plt


def plot_waveform(ax, time, data, length):
    ax.clear()

    channels = data[:, None] if data.ndim == 1 else data
    channel_count = channels.shape[1]

    if channel_count == 1:
        labels = ["Mono"]
    elif channel_count == 2:
        labels = ["Left channel", "Right channel"]
    else:
        labels = [f"Channel {i + 1}" for i in range(channel_count)]

    for channel, label in enumerate(labels):
        ax.plot(time, channels[:, channel], label=label)

    ax.set_xlabel("Time [s]")
    ax.set_ylabel("Amplitude")
    ax.set_xlim(0, length)
    ax.legend()


def plot_spectrum(frequencies, amplitudes):
    return "Plot spectrum"
