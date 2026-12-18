=====
Usage
=====

This guide explains how to use ActiveWallpaper and its interactive features.

Starting the Application
========================

Activate your virtual environment and run:

.. code-block:: bash

   python main.py

The wallpaper window will appear fullscreen on your display.

User Interface
==============

The wallpaper interface is minimal and intuitive:

- **Background**: Dark gradient canvas
- **Landscape**: 3D grid surface that responds to interactions
- **Nodes**: Visual markers that appear when you interact
- **Status**: Real-time response to keyboard and audio input

Interactive Features
====================

Keyboard Interaction
--------------------

**Press any key** to create visual effects:

- Each key press creates a visual "node" on the landscape
- The nodes are color-coded by key
- Nodes fade over time and eventually disappear
- Pressing the same key multiple times creates multiple nodes

.. code-block:: text

   Example:
   Press 'A' → Red node appears at a random location
   Press 'B' → Blue node appears at a different location
   Press 'A' again → Another red node appears

Audio Visualization
-------------------

The wallpaper responds to ambient sound from your microphone:

- **Louder sounds** → Stronger visual distortion
- **Quieter sounds** → Subtle effects
- **Music** → Visual rhythms follow the beat
- **Speech** → Noticeable reactions to voice

**To enable audio visualization:**

1. Ensure your microphone is connected and enabled
2. Check Windows Settings > Privacy > Microphone
3. Grant the application microphone permission
4. The wallpaper will automatically respond

Navigation
----------

Currently, keyboard navigation for camera movement is commented out in the code. To enable it:

1. Open ``views/gl_widget.py``
2. Uncomment the camera interaction methods (lines 64-131)
3. Restart the application

**Available Controls** (when enabled):

- **Left Mouse Button + Drag**: Rotate camera around the landscape
- **Right Mouse Button + Drag**: Pan camera
- **Scroll Wheel**: Zoom in/out

Performance Monitoring
======================

The wallpaper runs at approximately 60 FPS (frames per second). You can monitor performance:

- **Watch for smooth animation**: Smooth interaction means good performance
- **Check CPU/GPU usage**: Monitor with Task Manager (Ctrl+Shift+Esc)
- **Listen for audio feedback**: Audio processing happens in real-time

Tips for Best Experience
========================

**Optimal Setup**

- Run fullscreen for best immersion
- Ensure good lighting for microphone input
- Position microphone to pick up ambient sound
- Use headphones if you don't want external audio affecting visuals

**Performance Tips**

- Close heavy applications for best performance
- Update GPU drivers for stability
- Run at native screen resolution
- Disable unnecessary Windows visual effects

**Audio Tips**

- Microphone sensitivity is automatic
- Louder ambient sound provides more visual feedback
- Music provides rhythmic visual patterns
- Quiet environments may not trigger audio visualization

Customization
=============

Configuration options are available in ``core/app_colors.py``:

- **Color Scheme**: Change colors for different nodes
- **Landscape Settings**: Adjust grid size and animation speed

See :doc:`configuration` for detailed customization options.

Exiting the Application
=======================

**Method 1**: Press ``Alt + F4``

**Method 2**: Press ``Escape`` (if implemented)

**Method 3**: Click the window close button

**Method 4**: Use Task Manager (Ctrl+Shift+Esc)

Advanced Usage
==============

Logging Key Presses
-------------------

The application can log key presses (feature under development):

.. code-block:: python

   # In controllers/main_window_controller.py
   # Uncomment DatabaseManager lines to enable logging
   self.dbManager = DatabaseManager()
   self.dbManager.moveToThread(self.dbThread)
   self.dbThread.start()

**Note**: This feature is currently disabled due to threading complexities.

Custom Keyboard Handlers
------------------------

To add custom keyboard handling:

1. Edit ``views/main_window.py``
2. Modify the ``keyPressEvent`` method:

   .. code-block:: python

      def keyPressEvent(self, event, /):
          key = str(event.key())
          # Add custom logic here
          self.glWidget.addNode(key)

Troubleshooting
===============

**No visual response to keyboard input?**

   - Ensure the window has focus (click on it)
   - Check if nodes are being created by looking at console output
   - Verify GPU is functioning properly

**Audio not responding?**

   - Microphone might not be working - test in Windows Sound Settings
   - App might need microphone permission - check Settings > Privacy
   - Try increasing ambient sound volume
   - Check ``core/sound_listener.py`` debug output

**Low frame rate?**

   - Close other applications
   - Update GPU drivers
   - Lower system visual effects
   - Check GPU temperature

For more troubleshooting, see :doc:`../faq`.

Next Steps
==========

- :doc:`configuration` - Customize the wallpaper
- :doc:`../developer_guide/architecture` - Learn how it works
- :doc:`../developer_guide/extending` - Create custom modifications
