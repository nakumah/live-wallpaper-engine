============
Installation
============

This guide provides detailed installation instructions for ActiveWallpaper on Windows.

Prerequisites
=============

Before installing ActiveWallpaper, ensure you have the following installed:

**Python 3.8+**
   Download from `python.org <https://www.python.org/downloads/>`_

   Verify installation:

   .. code-block:: bash

      python --version

**Git** (optional, for cloning from GitHub)
   Download from `git-scm.com <https://git-scm.com/>`_

**Visual C++ Build Tools** (required for some dependencies)
   Download from `Microsoft <https://visualstudio.microsoft.com/visual-cpp-build-tools/>`_

**GPU with OpenGL 3.3+ Support**
   - NVIDIA GeForce series
   - AMD Radeon series
   - Intel Iris/UHD graphics
   - Most modern integrated GPUs support OpenGL 3.3+

Installation Steps
==================

1. Clone the Repository
-----------------------

.. code-block:: bash

   git clone https://github.com/yourusername/ActiveWallpaper.git
   cd ActiveWallpaper

Alternatively, download the ZIP file from GitHub and extract it.

2. Create Virtual Environment
-----------------------------

.. code-block:: bash

   # Create virtual environment
   python -m venv venv

   # Activate it
   venv\Scripts\activate

**Note**: On PowerShell, you might need to run:

.. code-block:: powershell

   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   venv\Scripts\Activate.ps1

3. Install Dependencies
-----------------------

.. code-block:: bash

   pip install --upgrade pip
   pip install -r requirements.txt

This installs all required packages:

- **PySide6**: Qt framework for GUI
- **PyOpenGL**: OpenGL bindings for Python
- **numpy**: Numerical computing
- **sounddevice**: Audio input handling
- **pynput**: Keyboard event handling
- **pandas**: Data manipulation (for future features)

4. Verify Installation
----------------------

.. code-block:: bash

   python -c "import PySide6; import OpenGL; print('Installation successful!')"

If you see "Installation successful!" without errors, you're ready to go!

Running the Application
=======================

With your virtual environment activated:

.. code-block:: bash

   python main.py

The application window should appear on your screen.

Troubleshooting Installation Issues
===================================

**ModuleNotFoundError: No module named 'PySide6'**

   This means the requirements weren't installed properly. Try:

   .. code-block:: bash

      pip install --force-reinstall -r requirements.txt

**OpenGL errors (libGL not found, etc.)**

   - Update your GPU drivers to the latest version
   - On Intel GPUs, install Intel Graphics drivers
   - On NVIDIA, ensure NVIDIA drivers are updated
   - On AMD, update AMD Radeon drivers

**Permission denied errors**

   - Try running as Administrator
   - Ensure the venv is activated (see step 2)

**PyOpenGL_accelerate installation fails**

   This dependency is optional. The application will work without it, but performance may be reduced:

   .. code-block:: bash

      pip install -r requirements.txt --ignore-installed PyOpenGL_accelerate

**Audio input errors**

   - Check Windows Settings > Privacy > Microphone
   - Ensure your app has microphone permissions
   - Verify the microphone is not muted

**Window appears but is black/not rendering**

   - Update GPU drivers
   - Check if OpenGL is properly installed: ``glxinfo`` or use GPU Z to verify
   - Try running in compatibility mode

Getting Help
============

If you encounter issues:

1. Check the :doc:`../faq`
2. Review :doc:`getting_started` troubleshooting section
3. Check GitHub Issues: `ActiveWallpaper Issues <https://github.com/yourusername/ActiveWallpaper/issues>`_

Next Steps
==========

- :doc:`usage` - Learn how to use the application
- :doc:`configuration` - Customize the experience
- :doc:`../developer_guide/setup` - Set up development environment
