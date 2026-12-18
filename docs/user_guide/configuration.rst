=============
Configuration
=============

This guide explains how to customize ActiveWallpaper to your preferences.

Configuration Files
===================

ActiveWallpaper uses the following configuration files:

- ``core/app_colors.py`` - Color scheme and theme
- ``views/gl_widget.py`` - Graphics settings
- ``core/sound_listener.py`` - Audio settings
- ``core/key_logger.py`` - Keyboard handling

Color Customization
===================

The application uses a predefined color palette defined in ``core/app_colors.py``.

Modifying Colors
-----------------

1. Open ``core/app_colors.py``
2. Modify the hex color values in the ``AppColors`` class:

   .. code-block:: python

      class AppColors:
          dark_rbg = "#222428"           # Background
          danger_rbg = "#EB445A"         # Node color
          primary_rbg = "#07293E"        # Primary accent
          # ... more colors

3. Restart the application

**Available Color Categories**:

- ``primary/secondary/tertiary`` - Main theme colors
- ``success/danger/warning`` - Status indicator colors
- ``light/dark`` - Brightness levels
- ``highlight`` - Accent color

Graphics Settings
=================

Frame Rate Configuration
------------------------

Edit ``views/gl_widget.py`` to change frame rate:

.. code-block:: python

   # In __init__ method
   self.__frameTimer.setInterval(16)  # 16ms ≈ 60 FPS
   # Change 16 to 33 for 30 FPS, 8 for 120 FPS, etc.

Landscape Settings
-------------------

Customize the landscape appearance in ``models/landscape.py``:

.. code-block:: python

   # Modify grid size, animation speed, etc.
   # (Details depend on current implementation)

Audio Settings
==============

Microphone Sensitivity
----------------------

Edit ``core/sound_listener.py`` to adjust audio response:

.. code-block:: python

   self.__timer.setInterval(100)  # Sensitivity update interval (ms)
   # Lower = more responsive, Higher = smoother

Microphone Input Channel
------------------------

.. code-block:: python

   self.__ipStream = sd.InputStream(
       callback=self.audioCallback,
       channels=2,              # Stereo input
       samplerate=44100         # Sample rate
   )

**Common adjustments**:

- ``channels=1`` - Mono input
- ``samplerate=48000`` - Higher quality
- ``samplerate=22050`` - Lower CPU usage

Keyboard Settings
=================

Key Response Timing
-------------------

Edit ``core/key_logger.py`` to adjust keyboard response:

.. code-block:: python

   # Modify listener settings
   self.__listener = Listener(
       on_press=self.onKeyPress,
       on_release=self.onKeyRelease
   )

Adding Custom Key Handlers
---------------------------

Modify ``views/main_window.py``:

.. code-block:: python

   def keyPressEvent(self, event, /):
       key = str(event.key())

       # Custom logic
       if event.key() == Qt.Key.Key_Escape:
           self.close()
       else:
           self.glWidget.addNode(key)

Window Settings
===============

Window Resolution
------------------

Edit ``views/main_window.py``:

.. code-block:: python

   self.resize(800, 600)  # Window size
   self.setWindowState(Qt.WindowState.WindowMaximized)  # Fullscreen

Window Decoration
------------------

.. code-block:: python

   # Frameless window
   self.setWindowFlag(Qt.FramelessWindowHint | Qt.Window)

   # To show window frame, comment out above and use:
   # (Nothing - default frame)

Dark Mode Support
-----------------

In ``main.py``, uncomment for dark mode:

.. code-block:: python

   # os.environ["QT_QPA_PLATFORM"] = "windows:darkmode=0"

Landscape Animation
===================

Time Step Settings
-------------------

Edit ``models/landscape.py``:

.. code-block:: python

   def setTimeStep(self, t):
       # Adjust animation speed based on time
       # Lower multipliers = slower animation
       # Higher multipliers = faster animation
       pass

Node Lifetime
--------------

Configure how long nodes remain visible:

.. code-block:: python

   # In models/node.py
   # Adjust fade-out timing and lifetime
   LIFETIME = 5.0  # Seconds (example)

Performance Optimization
=========================

For Lower-End Systems
---------------------

1. Reduce frame rate:

   .. code-block:: python

      self.__frameTimer.setInterval(33)  # 30 FPS instead of 60

2. Reduce landscape complexity (if configurable)

3. Lower audio sample rate:

   .. code-block:: python

      samplerate=22050  # Instead of 44100

4. Disable unused features

For Higher-End Systems
----------------------

1. Increase frame rate:

   .. code-block:: python

      self.__frameTimer.setInterval(8)  # 120+ FPS

2. Increase resolution:

   .. code-block:: python

      self.resize(1920, 1080)

3. Increase audio quality:

   .. code-block:: python

      samplerate=48000

Configuration Best Practices
=============================

**Before modifying**:

1. Make a backup of the original file
2. Change only one setting at a time
3. Restart the app to see changes
4. Document your changes

**Testing changes**:

1. Monitor performance (Task Manager)
2. Check visual quality
3. Test audio responsiveness
4. Test keyboard responsiveness

Advanced Configuration
======================

Environment Variables
----------------------

You can set environment variables before running:

.. code-block:: bash

   set QT_QPA_PLATFORM=windows
   python main.py

Common Qt environment variables:

- ``QT_QPA_PLATFORM`` - Display platform
- ``QT_LOGGING_RULES`` - Debug logging
- ``QT_DEBUG_PLUGINS`` - Plugin debugging

Python Environment
-------------------

Create a `.env` file for environment-specific settings (future implementation):

.. code-block:: bash

   AUDIO_ENABLED=true
   KEYBOARD_ENABLED=true
   LANDSCAPE_COMPLEXITY=high

Next Steps
==========

- :doc:`usage` - Learn how to use current settings
- :doc:`../developer_guide/extending` - Create custom modifications
- :doc:`../faq` - Common configuration questions
