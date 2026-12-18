===
FAQ
===

Frequently asked questions about ActiveWallpaper.

Installation & Setup
====================

**Q: What are the system requirements?**

A: Windows 10 or later, Python 3.8+, GPU with OpenGL 3.3+ support, and a microphone for audio features.

**Q: Can I use it on Linux or macOS?**

A: The current code targets Windows (uses Windows-specific window APIs). Linux/macOS support would require modifications.

**Q: How do I install Python?**

A: Download from `python.org <https://www.python.org/downloads/>`_ and follow the installer. Make sure to check "Add Python to PATH".

**Q: I get "Module not found" errors when running. What do I do?**

A: Ensure your virtual environment is activated (you should see ``(venv)`` in your terminal prompt). Then reinstall requirements:

.. code-block:: bash

   pip install --force-reinstall -r requirements.txt

**Q: Do I need Visual C++ Build Tools?**

A: Some dependencies require compilation. If you get compilation errors during installation, install Visual C++ Build Tools.

Usage Questions
===============

**Q: Why isn't the window showing?**

A:
- Try updating your GPU drivers
- Check if OpenGL is properly installed
- Try running in compatibility mode
- Check :doc:`user_guide/installation` for detailed troubleshooting

**Q: The window is black/not rendering. What's wrong?**

A: This usually indicates an OpenGL issue:
- Update GPU drivers
- Try a different graphics API if available
- Verify your GPU supports OpenGL 3.3+

**Q: Can I move the camera around?**

A: Yes! Uncomment the camera interaction code in ``views/gl_widget.py`` (lines 64-131). Then:
- Left mouse drag: Rotate
- Right mouse drag: Pan
- Scroll wheel: Zoom

**Q: How do I change the colors?**

A: Edit ``core/app_colors.py`` and modify the hex color values in the ``AppColors`` class. Restart the app to see changes.

**Q: My microphone isn't responding. What should I do?**

A:
1. Check Settings > Privacy > Microphone
2. Ensure the app has microphone permission
3. Test microphone in Windows Sound Settings
4. Try increasing ambient sound volume
5. Check if audio is muted in the system tray

**Q: Can I set it as my actual Windows wallpaper?**

A: Not directly (would require Windows API integration). The main window currently runs as a regular application window.

Performance Issues
==================

**Q: The app is running slowly. How can I improve performance?**

A:
1. Close other applications
2. Update GPU drivers
3. Lower frame rate (see :doc:`user_guide/configuration`)
4. Reduce landscape complexity
5. Lower audio sample rate

**Q: What's the target frame rate?**

A: The app targets 60 FPS, which is smooth for most displays. You can adjust this in ``views/gl_widget.py``.

**Q: Does it use a lot of CPU/GPU?**

A: Minimal impact - it's designed to be lightweight. GPU usage depends on window size and landscape complexity.

**Q: Why does it lag when lots of keys are pressed?**

A: Many nodes being rendered simultaneously can impact performance. The app automatically removes old nodes to manage this.

Feature Questions
==================

**Q: Can I use this as a screensaver?**

A: Not directly, but you could modify the code to integrate with Windows screensaver APIs.

**Q: Can I record the visualization?**

A: Not built-in, but you could use screen recording software like OBS or Windows Game Bar (Win+G).

**Q: Can it play music?**

A: It responds to ambient sound, but doesn't play music directly. It reacts to sound from your environment.

**Q: Can I export the visualization?**

A: Not currently, but you could add video export by recording OpenGL output to a file.

**Q: Is there a multiplayer version?**

A: Not currently, but you could add networking features to share visualizations.

Development Questions
======================

**Q: How do I contribute?**

A: See :doc:`developer_guide/contributing` for detailed guidelines.

**Q: Can I use parts of this code in my own project?**

A: See the LICENSE file for terms. Generally, you must include the license notice.

**Q: How do I add custom features?**

A: See :doc:`developer_guide/extending` for detailed guides on extending the application.

**Q: Where's the documentation for the code?**

A: Check the docstrings in source files. Build Sphinx docs with ``make html`` in the docs folder.

**Q: How do I run tests?**

A: Use pytest:

.. code-block:: bash

   pytest

**Q: Can I modify and redistribute this?**

A: Yes, under the terms of the license (see LICENSE file). You must include the license notice.

Troubleshooting
===============

**Q: I get an ImportError for PySide6/OpenGL**

A: Reinstall in your virtual environment:

.. code-block:: bash

   pip install --force-reinstall PySide6 PyOpenGL

**Q: "glutInit() failed" error**

A: This is fixed in recent versions. Make sure you're running the latest code from the repository.

**Q: My GPU isn't being used**

A: Check if integrated graphics is being used instead:
- NVIDIA: Adjust GPU in NVIDIA Control Panel
- AMD: Adjust in Radeon Settings
- Intel: Use Intel Graphics Settings

**Q: The app crashes on startup**

A: Check the error message:
- If it mentions audio: Check microphone setup
- If it mentions OpenGL: Update GPU drivers
- If it mentions Qt: Reinstall PySide6

**Q: Audio/keyboard not working properly**

A: Check permissions:
- Windows Settings > Privacy > Microphone (for audio)
- Task Manager > Startup > Disable conflicting keyboard apps
- Try running as Administrator

Keyboard Shortcuts
==================

**Current Shortcuts**:

- ``Alt + F4`` - Close application
- (Camera interactions can be enabled - see usage documentation)

**Planned Shortcuts** (if implemented):

- ``ESC`` - Return to default view
- ``R`` - Reset camera
- ``P`` - Pause/resume
- ``M`` - Toggle mute

General Questions
=================

**Q: What's the license?**

A: See :doc:`license` for details.

**Q: Who created this?**

A: See README.md for author information.

**Q: Can I use this commercially?**

A: See the LICENSE file for terms.

**Q: Where do I report bugs?**

A: `GitHub Issues <https://github.com/yourusername/ActiveWallpaper/issues>`_

**Q: Where do I ask questions?**

A: `GitHub Discussions <https://github.com/yourusername/ActiveWallpaper/discussions>`_

**Q: Is there a Discord/Slack community?**

A: Check the main README for community links.

Can't Find the Answer?
======================

- Check :doc:`user_guide/installation` for setup issues
- Check :doc:`user_guide/usage` for usage questions
- Check :doc:`developer_guide/setup` for development questions
- Open an issue on GitHub
- Check GitHub Discussions

We're here to help!
