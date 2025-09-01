import sys
import sounddevice as sd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from queue import Queue, Empty
from collections import deque

# --- Audio Stream Parameters ---
samplerate = 44100  # Samples per second
channels = 1  # Mono input
window = 1000  # Display window size (number of frames)

# --- Data Queue and Buffer ---
# A thread-safe queue to pass data from the callback to the main thread
q = Queue()
# A fixed-size buffer (deque) to store audio data for the rolling plot
plotdata = deque(maxlen=window)
# Initialize the buffer with zeros
for _ in range(window):
    plotdata.append(np.array([0.0]))

# --- Matplotlib Figure Setup ---
fig, ax = plt.subplots(figsize=(10, 4))
line, = ax.plot(np.zeros(window))
ax.set_title("Real-time Microphone Waveform")
ax.set_xlabel("Time (frames)")
ax.set_ylabel("Amplitude")
# ax.set_ylim([-1, 1])  # Assuming float32 data
ax.set_xlim([0, window])
plt.show(block=False)  # Important for non-blocking plot display
fig.canvas.draw()
background = fig.canvas.copy_from_bbox(ax.bbox)


# --- Callback and Animation Functions ---
def audio_callback(indata, frames, time, status):
    """This is called (from a separate thread) for each audio block."""
    if status:
        print(status, file=sys.stderr)
    q.put(indata.copy())


def update_plot(frame):
    """This is called by FuncAnimation to update the plot."""
    global plotdata
    while True:
        try:
            # Get the latest data from the queue
            data = q.get_nowait()
            print(data.shape, np.max(data))
            # Append the new data to the plot buffer
            plotdata.extend(data)
        except Empty:
            break

    # Update the plot with the new data
    line.set_ydata(plotdata)
    fig.canvas.restore_region(background)
    ax.draw_artist(line)
    fig.canvas.blit(ax.bbox)
    return line,


# --- Main Program Flow ---
print("Starting real-time graph... (Press Ctrl+C to stop)")
ani = FuncAnimation(fig, update_plot, interval=30, blit=True)

try:
    with sd.InputStream(samplerate=samplerate, channels=channels, callback=audio_callback):
        plt.show()

except KeyboardInterrupt:
    print("\nStopping graph.")
except Exception as e:
    print(f"An error occurred: {e}")