============
Architecture
============

This guide explains the architecture and design of ActiveWallpaper.

System Overview
===============

ActiveWallpaper follows a **Model-View-Controller (MVC)** architecture pattern:

.. code-block:: text

   ┌─────────────────────────────────────────────┐
   │          Main Application (main.py)         │
   └────────────────┬────────────────────────────┘
                    │
         ┌──────────┴──────────┐
         │                     │
    ┌────▼────┐          ┌────▼─────┐
    │  View   │          │Controller │
    │ (GUI)   │          │ (Logic)   │
    └────┬────┘          └────┬──────┘
         │                    │
         ├─────────┬──────────┤
         │         │          │
    ┌────▼──┐ ┌───▼──┐ ┌─────▼────┐
    │Models │ │Core  │ │Threading │
    └───────┘ └──────┘ └──────────┘

Component Breakdown
===================

**View Layer** (``views/``)

- ``main_window.py`` - Main application window
- ``gl_widget.py`` - OpenGL rendering surface

**Controller Layer** (``controllers/``)

- ``main_window_controller.py`` - Application logic and event handling

**Model Layer** (``models/``)

- ``landscape.py`` - 3D landscape data and animations
- ``node.py`` - Interactive node representation
- ``camera.py`` - Camera positioning and control
- ``axes.py`` - 3D coordinate axes rendering

**Core Utilities** (``core/``)

- ``key_logger.py`` - Keyboard input handling
- ``sound_listener.py`` - Audio input processing
- ``app_colors.py`` - Color scheme definitions
- ``db_manager.py`` - Database operations (WIP)

Data Flow
=========

User Input Flow
---------------

.. code-block:: text

   User Input
       │
       ├─► Keyboard Event
       │      │
       │      └─► KeyLoggerWorker (Thread)
       │             │
       │             └─► Signal: keyReleased
       │                   │
       │                   └─► MainWindowController.handleLoggerKeyPressed()
       │                        │
       │                        └─► GLWidget.addNode()
       │
       └─► Audio Input
              │
              └─► SoundListener (Thread)
                   │
                   └─► Signal: ampReady
                      │
                      └─► MainWindowController.handleListenerReady()
                           │
                           └─► GLWidget.applyNoise()

Rendering Flow
--------------

.. code-block:: text

   Timer (60 FPS)
       │
       └─► GLWidget.__handleFrameTimer()
           │
           ├─► Landscape.setTimeStep()
           ├─► Update Node positions
           ├─► Update Node health
           │
           └─► GLWidget.update() (triggers repaint)
               │
               └─► GLWidget.paintGL()
                   │
                   ├─► glClear()
                   ├─► gluLookAt() (camera setup)
                   │
                   ├─► Landscape.draw()
                   ├─► Nodes drawing
                   │
                   └─► Swap buffers (display)

Threading Model
===============

ActiveWallpaper uses multi-threading for responsive UI:

**Main Thread**
   - GUI rendering (OpenGL)
   - Event loop processing
   - Window management

**KeyLogger Thread**
   - Monitors keyboard input
   - Emits signals to main thread
   - Non-blocking input handling

**SoundListener Thread**
   - Processes audio stream
   - Calculates amplitude
   - Emits signals at regular intervals

**Thread Synchronization**

All worker threads communicate with the main thread via Qt signals:

.. code-block:: python

   # In KeyLoggerWorker
   keyReleased = Signal(str)  # Thread-safe signal

   def onKeyRelease(self, key):
       self.keyReleased.emit(key)  # Signal to main thread

   # In MainWindowController
   def __configure(self):
       self.keyLogger.keyReleased.connect(
           self.handleLoggerKeyPressed
       )  # Main thread processes signal

**Thread Safety Notes**

- Never call Qt/OpenGL directly from worker threads
- Use signals for thread communication
- Use locks/mutexes when accessing shared data
- Keep worker threads lightweight

Graphics Pipeline
==================

OpenGL Rendering
-----------------

.. code-block:: text

   Initialize Context (initializeGL)
       │
       ├─► Set clear color
       ├─► Enable depth testing
       ├─► Enable blending
       │
       └─► Initialize models (Landscape, Axes)
           │
           └─► Load shaders
               └─► Compile GPU code

Frame Rendering (paintGL)
--------------------------

.. code-block:: python

   glClear()              # Clear color and depth buffers
   glLoadIdentity()       # Reset transformation matrix
   gluLookAt()            # Set camera view

   landscape.draw()       # Draw 3D landscape
   nodes.draw()           # Draw interactive nodes
   axes.draw()            # Draw coordinate system (if enabled)

   # OpenGL automatically swaps buffers

**Key OpenGL Concepts**

- **Vertex Buffer Objects (VBO)**: GPU memory for geometry
- **Shaders**: GPU programs for per-vertex/pixel operations
- **Matrices**: Transformation matrices for 3D projection
- **Blending**: Alpha transparency support

Camera System
=============

Camera Control
--------------

.. code-block:: python

   class Camera:
       def __init__(self):
           self.location = QVector3D(x, y, z)      # Camera position
           self.focusPoint = QVector3D(x, y, z)    # Look-at point
           self.up = QVector3D(0, 1, 0)            # Up direction
           self.aspectRatio = width / height

The camera uses these parameters for the view matrix:

.. code-block:: python

   gluLookAt(
       camera.location.x(), camera.location.y(), camera.location.z(),
       camera.focusPoint.x(), camera.focusPoint.y(), camera.focusPoint.z(),
       camera.up.x(), camera.up.y(), camera.up.z()
   )

Landscape System
================

Landscape Representation
------------------------

The landscape is a 3D grid/mesh that:

- Deforms in response to events (keyboard, audio)
- Animates smoothly over time
- Uses time-stepping for physics simulation
- Stores vertices and indices for efficient rendering

**Key Methods**

- ``setTimeStep(t)`` - Update animation based on elapsed time
- ``draw(camera)`` - Render the landscape
- ``getVertexAtSlot(slot)`` - Get position for node placement
- ``getEmptySlot()`` - Find unused landscape position

Node System
===========

Node Lifecycle
--------------

.. code-block:: text

   User presses key
       │
       └─► GLWidget.addNode(key)
           │
           ├─► Check if node already exists
           │   ├─ Yes: Heal existing node
           │   └─ No: Create new node
           │
           ├─► Position node on landscape
           ├─► Start fade-out timer
           │
           └─► Emit signal when done

**Node States**

- **Active**: Visible on screen, fading out
- **Injured**: Temporarily inactive
- **Dead**: Removed from rendering

**Signal System**

.. code-block:: python

   class Node:
       dead = Signal()  # Emitted when node lifetime ends

       def hurt(self):
           # Increase damage
           # May eventually emit dead signal

Configuration System
====================

Color Management
----------------

Centralized in ``core/app_colors.py``:

.. code-block:: python

   appColors = AppColors()
   color = QColor(appColors.dark_rbg)

This allows easy theme switching and consistent color usage.

Performance Considerations
==========================

Optimization Techniques
-----------------------

1. **GPU Acceleration**
   - Offload geometry processing to GPU
   - Use vertex shaders for animations
   - Batch rendering calls

2. **Memory Management**
   - Reuse buffers where possible
   - Limit node count with aging
   - Stream audio efficiently

3. **Thread Efficiency**
   - Workers avoid blocking main thread
   - Signals minimize main thread work
   - Proper thread cleanup

**Common Bottlenecks**

- OpenGL context switching
- CPU-GPU data transfer
- Audio sampling and processing
- Keyboard event handling

Best Practices for Contributors
================================

1. **Respect the Architecture**
   - Keep models separate from views
   - Use signals for thread communication
   - Avoid tight coupling

2. **Follow Thread Safety**
   - Don't call OpenGL from worker threads
   - Use signals for synchronization
   - Protect shared data

3. **Maintain Performance**
   - Profile code before optimizing
   - Avoid per-frame allocations
   - Minimize main thread blocking

4. **Write Clean Code**
   - Add docstrings (Google format)
   - Use type hints
   - Comment non-obvious logic

Next Steps
==========

- :doc:`setup` - Set up development environment
- :doc:`contributing` - Contribute to the project
- :doc:`extending` - Extend with custom features
