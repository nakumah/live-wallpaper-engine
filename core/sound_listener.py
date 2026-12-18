"""Audio input monitoring and real-time amplitude analysis.

This module provides real-time audio input monitoring using the sounddevice
library. It captures audio from the system's microphone and calculates
amplitude measurements in real-time.

The SoundListener is a Qt worker object that emits signals with amplitude
data at regular intervals, allowing the main thread to respond to audio
input without blocking.

Attributes:
    SoundListener: Qt worker for audio monitoring.

Example:
    Use in a Qt application::

        from core.sound_listener import SoundListener
        from PySide6.QtCore import QThread

        # Create worker and thread
        worker = SoundListener()
        thread = QThread()

        # Move worker to thread
        worker.moveToThread(thread)

        # Connect signals
        worker.ampReady.connect(handle_amplitude)

        # Start
        thread.start()
        worker.start()
"""
import numpy as np
import sounddevice as sd
from PySide6.QtCore import QTimer, QObject, Signal


class SoundListener(QObject):
    """Qt worker for monitoring audio input and amplitude.

    This class listens to microphone input using sounddevice and calculates
    real-time amplitude measurements. It emits signals with amplitude data
    at regular intervals (default: 100ms).

    The worker runs in a separate thread and communicates with the main
    thread through Qt signals, allowing responsive UI updates based on
    audio input.

    Attributes:
        ampReady (Signal): Emitted when new amplitude data is ready.
            Args: float - The normalized amplitude (0.0 to 1.0+).

    Args:
        parent (QObject, optional): Qt parent object for memory management.

    Example:
        Monitor audio amplitude::

            listener = SoundListener()

            def on_amplitude(amplitude):
                print(f"Volume level: {amplitude:.2f}")

            listener.ampReady.connect(on_amplitude)
            listener.start()

            # In a Qt thread context
            # listener.stop() to stop monitoring

    Note:
        - This worker should be run in a separate QThread
        - Audio stream is created lazily in start() for better error handling
        - Timer can be adjusted for different response frequencies
        - Amplitude is calculated using L2 norm (Euclidean norm)
        - Stereo (2-channel) input is used by default

    Technical Details:
        - Uses sounddevice's InputStream for async audio capture
        - Calculates amplitude as: norm(samples) / num_frames
        - Timer triggers signal emission at regular intervals
        - Callback runs in audio thread for low-latency input
    """

    ampReady = Signal(float)

    def __init__(self, parent=None):
        """Initialize the SoundListener.

        Args:
            parent (QObject, optional): Qt parent object for memory management.

        Note:
            The audio input stream is not created until start() is called.
            This allows for proper error handling in case the audio device
            is not available.
        """
        super().__init__(parent=parent)
        self.__amp = 1.0
        self.__timer = QTimer()
        self.__timer.setSingleShot(False)
        self.__timer.setInterval(100)
        self.__timer.timeout.connect(self.__handleTimerTimeout)

        self.__ipStream = None

    def start(self):
        """Start monitoring audio input.

        Creates the audio input stream and starts the timer for regular
        amplitude updates. If stream creation fails, an error is logged
        but the application continues running.

        The audio stream captures stereo (2-channel) audio at 44100 Hz sample rate.

        Signals:
            ampReady: Emitted at timer intervals (default: 100ms) with current amplitude.

        Note:
            - Requires microphone permissions and hardware
            - If audio device is unavailable, prints error but doesn't raise
            - Previous stream is closed if start() is called multiple times

        Example:
            Start listening for audio::

                listener = SoundListener()
                listener.ampReady.connect(update_visuals)
                listener.start()
        """
        try:
            if self.__ipStream is None:
                self.__ipStream = sd.InputStream(callback=self.audioCallback, channels=2, samplerate=44100)
            self.__ipStream.start()
            self.__timer.start()
        except Exception as e:
            print(f"Error starting sound listener: {e}")

    def stop(self):
        """Stop monitoring audio input.

        Stops the audio input stream and the timer. Cleans up resources.

        Note:
            - Safe to call even if not started
            - After calling stop(), the worker can be restarted with start()
            - Should be called before destroying the worker

        Example:
            Clean shutdown::

                listener.stop()
                thread.quit()
                thread.wait()
        """
        if self.__ipStream:
            self.__ipStream.stop()
        self.__timer.stop()
        self.__ipStream = None

    def __handleTimerTimeout(self):
        """Handle timer timeout by emitting current amplitude.

        Called by the timer at regular intervals (default: 100ms).
        Emits the current amplitude value through the ampReady signal.

        This method runs in the main thread, allowing thread-safe signal
        emission even though the audioCallback runs in a separate thread.

        Signals:
            ampReady: Emitted with current amplitude value.
        """
        self.ampReady.emit(self.__amp)

    def audioCallback(self, indata, frames, time, status):
        """Process incoming audio data.

        Called by sounddevice's InputStream callback when audio data is available.
        This runs in the audio thread for low-latency processing.

        Calculates the amplitude of the incoming audio using the L2 norm
        (Euclidean norm) across all channels.

        Args:
            indata (numpy.ndarray): Audio input data with shape (frames, channels).
                Values are in the range [-1.0, 1.0].
            frames (int): Number of audio frames in this callback.
            time: Timing information from sounddevice (not used).
            status (sounddevice.CallbackFlags): Status flags indicating any issues.
                - 0: No issues
                - input_underflow: Audio buffer underrun
                - input_overflow: Audio buffer overrun
                - Other flags: Various issues

        Note:
            - This runs in the audio callback thread, not the main thread
            - Must be thread-safe and not block
            - Modifies self.__amp which is read by __handleTimerTimeout

        Example:
            The amplitude calculation::

                # For stereo input with shape (frames, 2)
                amplitude = norm(indata) / frames
                # This measures total energy in the audio

        Warning:
            - Input overflow is detected and amplitude is reset to 0.0
            - Don't perform blocking operations here
            - Don't modify Qt objects directly (use signals)
        """
        """Called in audio thread. Compute average amplitude."""
        if status == sd.CallbackFlags.input_overflow:
            self.__amp = 0.0
            return
        self.__amp = np.linalg.norm(indata) / frames


    ampReady = Signal(float)

    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.__amp = 1.0
        self.__timer = QTimer()
        self.__timer.setSingleShot(False)
        self.__timer.setInterval(100)
        self.__timer.timeout.connect(self.__handleTimerTimeout)

        self.__ipStream = None

    def start(self):
        try:
            if self.__ipStream is None:
                self.__ipStream = sd.InputStream(callback=self.audioCallback, channels=2, samplerate=44100)
            self.__ipStream.start()
            self.__timer.start()
        except Exception as e:
            print(f"Error starting sound listener: {e}")

    def stop(self):
        if self.__ipStream:
            self.__ipStream.stop()
        self.__timer.stop()
        self.__ipStream = None

    def __handleTimerTimeout(self):
        self.ampReady.emit(self.__amp)

    def audioCallback(self, indata, frames, time, status):
        """Called in audio thread. Compute average amplitude."""
        if status == sd.CallbackFlags.input_overflow:
            self.__amp = 0.0
            return
        self.__amp = np.linalg.norm(indata) / frames

