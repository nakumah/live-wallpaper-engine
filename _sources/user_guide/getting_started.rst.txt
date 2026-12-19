===============
Getting Started
===============

Welcome to ActiveWallpaper! This guide will help you get up and running quickly.

What is ActiveWallpaper?
========================

ActiveWallpaper is an interactive desktop wallpaper engine for Windows that creates visually engaging backgrounds. Unlike static wallpapers, ActiveWallpaper responds to your computer usage in real-time:

- **Keyboard Interaction**: Press any key to create visual ripples and distortions on your wallpaper
- **Audio Visualization**: The wallpaper reacts to ambient sound picked up by your microphone
- **OpenGL Graphics**: Smooth, hardware-accelerated 3D graphics for a professional look

Key Features
============

✨ **Real-time Interactivity**
   Visual feedback responds instantly to your keyboard input and ambient sound

🎨 **Beautiful Graphics**
   Hardware-accelerated 3D rendering with smooth animations

🔧 **Customizable**
   Easy configuration for colors, animations, and behavior parameters

⚡ **Lightweight**
   Minimal performance impact on your system

System Requirements
===================

- **Operating System**: Windows 10 or later
- **Python**: 3.8 or higher
- **GPU**: Any GPU with OpenGL 3.3+ support
- **Audio Device**: Microphone for sound visualization (optional)

5-Minute Quick Start
====================

1. **Clone the repository**:

   .. code-block:: bash

      git clone https://github.com/yourusername/ActiveWallpaper.git
      cd ActiveWallpaper

2. **Create a virtual environment**:

   .. code-block:: bash

      python -m venv venv
      venv\Scripts\activate  # On Windows

3. **Install dependencies**:

   .. code-block:: bash

      pip install -r requirements.txt

4. **Run the application**:

   .. code-block:: bash

      python main.py

5. **Interact with the wallpaper**:

   - Press keys on your keyboard to create visual effects
   - Speak or play music near your microphone to trigger audio visualization

That's it! You should now see the interactive wallpaper running.

Next Steps
==========

- Read the :doc:`installation` guide for detailed setup instructions
- Check out :doc:`usage` to learn all the features
- Explore :doc:`configuration` to customize the wallpaper appearance
- Review the :doc:`../developer_guide/architecture` if you want to extend the application

Troubleshooting
===============

**Window doesn't appear?**
   - Ensure your GPU drivers are up to date
   - Check that OpenGL is properly installed
   - See the full :doc:`installation` guide

**No audio response?**
   - Check that microphone permissions are granted
   - Verify your microphone is working in Windows settings
   - Ensure the volume is high enough to trigger detection

**Performance issues?**
   - Close other GPU-intensive applications
   - Lower graphics settings if available
   - See performance tuning in :doc:`configuration`

For more help, see the :doc:`../faq` section.
