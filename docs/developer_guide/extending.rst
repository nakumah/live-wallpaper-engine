=========
Extending
=========

This guide explains how to extend ActiveWallpaper with custom features.

Extension Patterns
==================

There are several ways to extend ActiveWallpaper:

1. **Configuration Changes** - Modify colors, settings
2. **New Features** - Add new interaction modes
3. **Custom Models** - Create new landscape or animation systems
4. **Effects** - Add visual or audio effects
5. **Integration** - Connect with external systems

Adding Custom Keyboard Effects
===============================

Modify Key Handling
-------------------

Edit ``views/main_window.py``:

.. code-block:: python

   def keyPressEvent(self, event, /):
       key = str(event.key())

       # Custom key handling
       if event.key() == Qt.Key.Key_Escape:
           self.close()
       elif event.key() == Qt.Key.Key_Space:
           # Custom action for spacebar
           self.glWidget.createExplosion()
       else:
           # Default behavior
           self.glWidget.addNode(key)

Adding New Visual Effects
--------------------------

Create a new method in ``GLWidget``:

.. code-block:: python

   def createExplosion(self):
       """Create an explosion effect at the center of the screen.

       This creates a burst of nodes radiating outward.
       """
       center = self.__landscape.getVertexAtSlot(
           self.__landscape.getEmptySlot()
       )

       # Create multiple nodes in a pattern
       for i in range(10):
           node = Node(f"explosion_{i}")
           node.setCenter(center)
           self.__aliveNodes[f"explosion_{i}"] = node

Creating Custom Audio Effects
==============================

Extending SoundListener
-----------------------

Add new audio processing in ``core/sound_listener.py``:

.. code-block:: python

   class SoundListener(QObject):
       ampReady = Signal(float)
       frequencyReady = Signal(float)  # New signal

       def audioCallback(self, indata, frames, time, status):
           """Process audio input and extract features.

           Args:
               indata: Audio input samples.
               frames: Number of frames.
               time: Timestamp info.
               status: Status flags.
           """
           if status == sd.CallbackFlags.input_overflow:
               self.__amp = 0.0
               return

           # Existing amplitude calculation
           self.__amp = np.linalg.norm(indata) / frames

           # New: Calculate frequency information
           fft = np.fft.fft(indata[:, 0])
           frequencies = np.abs(fft)
           dominant_freq = np.argmax(frequencies)

           self.frequencyReady.emit(float(dominant_freq))

Connecting to Effects
---------------------

In ``MainWindowController``:

.. code-block:: python

   def __configure(self):
       # Existing connections
       self.keyLogger.keyReleased.connect(self.handleLoggerKeyPressed)
       self.soundListener.ampReady.connect(self.handleListenerReady)

       # New connection
       self.soundListener.frequencyReady.connect(self.handleFrequencyReady)

   def handleFrequencyReady(self, freq: float):
       """Handle frequency data from audio input."""
       # Apply frequency-based effect
       self.__view.glWidget.applyFrequencyEffect(freq)

Building Custom Landscape Systems
==================================

Extending the Landscape Model
------------------------------

Create a new landscape type:

.. code-block:: python

   # In models/landscape.py
   class WaveLandscape(Landscape):
       """Landscape with wave-based deformation."""

       def __init__(self):
           super().__init__()
           self.__wave_amplitude = 0.5

       def setTimeStep(self, t: float):
           """Update landscape with wave animation."""
           # Calculate wave using sine functions
           wave = self.__wave_amplitude * np.sin(t * 2 * np.pi)

           # Apply to vertices
           # ... implementation ...

Using Custom Landscape
-----------------------

In ``views/gl_widget.py``:

.. code-block:: python

   def __init__(self):
       super().__init__()

       # Use custom landscape
       self.__landscape = WaveLandscape()

       # Rest of initialization...

Adding New Interactive Objects
===============================

Creating a Custom Node Type
----------------------------

.. code-block:: python

   # In models/node.py
   class SpecialNode(Node):
       """A special node with unique behavior."""

       def __init__(self, pid: str):
           super().__init__(pid)
           self.__special_timer = 0

       def hurt(self):
           """Custom damage behavior."""
           self.__special_timer += 1

           # Special effect every 5 hurts
           if self.__special_timer % 5 == 0:
               self.applySpecialEffect()

       def applySpecialEffect(self):
           """Apply unique visual effect."""
           # Custom behavior
           pass

Using in GLWidget
-----------------

.. code-block:: python

   def __createNode(self, pid: str) -> str:
       # Use special node for certain keys
       if pid == "Key.space":
           node = SpecialNode(pid)
       else:
           node = Node(pid)

       # Rest of node setup...

Integrating External Systems
=============================

Connecting to Web APIs
----------------------

.. code-block:: python

   import asyncio
   import aiohttp

   class ExternalIntegration(QObject):
       """Integration with external services."""

       def __init__(self):
           super().__init__()

       async def fetchWeatherData(self):
           """Fetch weather data from API."""
           async with aiohttp.ClientSession() as session:
               async with session.get('https://api.weather.com/') as resp:
                   return await resp.json()

Sending Data to External Services
----------------------------------

.. code-block:: python

   def logToExternalService(self, event_data: dict):
       """Log events to external analytics."""
       # Send to your service
       # requests.post('https://your-analytics.com/log', json=event_data)
       pass

Adding Configuration Files
===========================

Creating a Config Module
------------------------

.. code-block:: python

   # In core/config.py
   import json
   from pathlib import Path

   class Config:
       """Application configuration manager."""

       def __init__(self, config_file: str = "config.json"):
           self.config_file = Path(config_file)
           self.settings = self._load_config()

       def _load_config(self) -> dict:
           """Load configuration from JSON file."""
           if self.config_file.exists():
               with open(self.config_file, 'r') as f:
                   return json.load(f)
           return self._default_config()

       def _default_config(self) -> dict:
           """Return default configuration."""
           return {
               "fps": 60,
               "audio_enabled": True,
               "keyboard_enabled": True,
               "colors": {
                   "primary": "#07293E",
                   "accent": "#2587B2",
               }
           }

       def save(self):
           """Save configuration to file."""
           with open(self.config_file, 'w') as f:
               json.dump(self.settings, f, indent=2)

Using Configuration
-------------------

.. code-block:: python

   # In main.py
   from core.config import Config

   config = Config()

   # In gl_widget.py
   self.__frameTimer.setInterval(1000 // config.settings["fps"])

Performance Optimization
========================

Profiling Your Extension
------------------------

.. code-block:: bash

   python -m cProfile -s cumulative main.py

Optimization Techniques
-----------------------

1. **GPU Optimization**:
   - Use vertex shaders for per-vertex computation
   - Batch rendering calls
   - Minimize texture uploads

2. **CPU Optimization**:
   - Cache results
   - Avoid per-frame allocations
   - Use numpy vectorization

3. **Memory Optimization**:
   - Reuse buffers
   - Limit object creation
   - Clean up old objects

Testing Your Extensions
=======================

Unit Tests
----------

.. code-block:: python

   # In tests/test_custom_node.py
   import pytest
   from models.node import SpecialNode

   def test_special_node_creation():
       node = SpecialNode("test")
       assert node.id() == "test"

   def test_special_effect_timing():
       node = SpecialNode("test")
       for i in range(5):
           node.hurt()
       # Assert effect was applied

Integration Tests
-----------------

.. code-block:: python

   # Test interaction between components
   def test_landscape_node_interaction():
       landscape = WaveLandscape()
       node = Node("test")
       landscape.flagSlot(0)
       # Assert node and landscape work together

Publishing Your Extension
==========================

Sharing Code
------------

1. Create a fork and feature branch
2. Submit a Pull Request
3. See :doc:`contributing` for guidelines

Community Extensions
--------------------

Consider publishing to the community:

- Create a separate repository
- Document usage and installation
- Link from main project README

Documentation
=============

Document your extension:

.. code-block:: python

   def createExplosion(self):
       """Create an explosion effect at the center of the screen.

       The explosion creates 10 nodes in a circular pattern that
       fade out over time, creating a burst effect.

       Example:
           >>> widget = GLWidget()
           >>> widget.createExplosion()

       Note:
           Requires the landscape to have available slots.

       Raises:
           ValueError: If no empty landscape slots available.
       """
       pass

Resources
=========

- :doc:`architecture` - Understand system design
- :doc:`setup` - Development setup
- OpenGL Tutorial: `learnopengl.com <https://learnopengl.com>`_
- PySide6 Docs: `doc.qt.io/qtforpython <https://doc.qt.io/qtforpython/>`_
- PyOpenGL Docs: `PyOpenGL <http://pyopengl.sourceforge.net/>`_

Next Steps
==========

- Explore the codebase: :doc:`architecture`
- Set up development: :doc:`setup`
- Contribute back: :doc:`contributing`
