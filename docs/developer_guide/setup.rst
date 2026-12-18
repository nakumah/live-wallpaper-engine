====
Setup
====

This guide explains how to set up your development environment for ActiveWallpaper.

Development Environment
=======================

Prerequisites
-------------

- Python 3.8 or higher
- Git
- Visual C++ Build Tools (for compiling some packages)
- A code editor (VS Code, PyCharm, etc.)
- OpenGL 3.3+ capable GPU

Setting Up Your Development Environment
========================================

1. Clone the Repository
-----------------------

.. code-block:: bash

   git clone https://github.com/yourusername/ActiveWallpaper.git
   cd ActiveWallpaper

2. Create Virtual Environment
-----------------------------

.. code-block:: bash

   python -m venv venv
   venv\Scripts\activate

3. Install Development Dependencies
------------------------------------

.. code-block:: bash

   # Upgrade pip
   pip install --upgrade pip

   # Install requirements
   pip install -r requirements.txt

   # Install development tools
   pip install pytest pytest-cov sphinx sphinx-rtd-theme myst-parser

4. Verify Installation
----------------------

.. code-block:: bash

   python -c "import PySide6, OpenGL; print('Ready for development!')"

Project Structure
=================

.. code-block:: text

   ActiveWallpaper/
   ├── main.py                    # Application entry point
   ├── requirements.txt            # Dependencies
   ├── README.md                   # Project readme
   │
   ├── controllers/                # MVC Controller layer
   │   └── main_window_controller.py
   │
   ├── views/                      # MVC View layer (GUI)
   │   ├── main_window.py
   │   └── gl_widget.py            # OpenGL rendering
   │
   ├── models/                     # MVC Model layer (data)
   │   ├── landscape.py
   │   ├── node.py
   │   ├── camera.py
   │   └── axes.py
   │
   ├── core/                       # Utilities and services
   │   ├── key_logger.py           # Keyboard handling
   │   ├── sound_listener.py       # Audio input
   │   ├── app_colors.py           # Color definitions
   │   ├── db_manager.py           # Database (WIP)
   │   └── helpers.py              # Helper functions
   │
   ├── docs/                       # Sphinx documentation
   │   ├── conf.py
   │   ├── index.rst
   │   ├── user_guide/
   │   ├── developer_guide/
   │   └── api/
   │
   └── .github/
       └── workflows/
           └── docs.yml            # Documentation build workflow

Code Style Guidelines
=====================

Python Style
------------

Follow PEP 8:

.. code-block:: bash

   # Install and run tools
   pip install flake8 black autopep8

   # Format code
   black .

   # Check style
   flake8 .

Naming Conventions
-------------------

- **Classes**: PascalCase (``MainWindow``, ``KeyLoggerWorker``)
- **Functions/Methods**: snake_case (``handle_key_press``, ``get_node``)
- **Constants**: UPPER_SNAKE_CASE (``MAX_NODES``, ``DEFAULT_FPS``)
- **Private Members**: ``__double_underscore`` prefix

Type Hints
----------

Always use type hints in new code:

.. code-block:: python

   def add_node(self, key: str) -> str:
       """Add a new node to the landscape.

       Args:
           key: The keyboard key that was pressed.

       Returns:
           The ID of the created node.
       """
       pass

Docstrings
----------

Use Google-style docstrings for all classes and functions:

.. code-block:: python

   def calculate_distance(point1: QVector3D, point2: QVector3D) -> float:
       """Calculate Euclidean distance between two 3D points.

       Args:
           point1: The first point in 3D space.
           point2: The second point in 3D space.

       Returns:
           The distance between the two points.

       Raises:
           TypeError: If points are not QVector3D instances.
       """
       if not isinstance(point1, QVector3D) or not isinstance(point2, QVector3D):
           raise TypeError("Points must be QVector3D instances")
       return point1.distanceToPoint(point2)

Testing
=======

Writing Tests
-------------

Create tests in a ``tests/`` directory:

.. code-block:: bash

   mkdir tests

**Example test file** (``tests/test_node.py``):

.. code-block:: python

   import pytest
   from models.node import Node

   def test_node_creation():
       node = Node("test_key")
       assert node.key() == "test_key"

   def test_node_lifetime():
       node = Node("test_key")
       initial_health = node.health()
       node.hurt()
       assert node.health() < initial_health

Running Tests
-------------

.. code-block:: bash

   # Run all tests
   pytest

   # Run with coverage
   pytest --cov=. --cov-report=html

   # Run specific test file
   pytest tests/test_node.py

Debugging
=========

Print Debugging
---------------

Add debug prints in your code:

.. code-block:: python

   print(f"DEBUG: Node position: {node.position()}")

Using a Debugger
-----------------

**VS Code**:

1. Install Python extension
2. Create ``.vscode/launch.json``:

   .. code-block:: json

      {
          "version": "0.2.0",
          "configurations": [
              {
                  "name": "Python: ActiveWallpaper",
                  "type": "python",
                  "request": "launch",
                  "program": "${workspaceFolder}/main.py",
                  "console": "integratedTerminal"
              }
          ]
      }

3. Set breakpoints and run

**PyCharm**:

1. Click Run → Debug
2. Set breakpoints by clicking line numbers
3. Step through code

Logging
-------

For more sophisticated debugging, use Python's logging module:

.. code-block:: python

   import logging

   logger = logging.getLogger(__name__)
   logger.debug("Detailed debug info")
   logger.info("General information")
   logger.warning("Warning message")
   logger.error("Error message")

Version Control
===============

Git Workflow
------------

1. Create a feature branch:

   .. code-block:: bash

      git checkout -b feature/my-feature

2. Make your changes and commit:

   .. code-block:: bash

      git add .
      git commit -m "Add my feature"

3. Push and create a pull request:

   .. code-block:: bash

      git push origin feature/my-feature

Commit Messages
---------------

Write clear, descriptive commit messages:

.. code-block:: text

   [feature] Add node animation system

   - Implemented smooth node fade-out
   - Added node lifespan configuration
   - Integrated with landscape updates

   Closes #123

**Message Format**:

- **Type**: [feature], [fix], [refactor], [docs], [test]
- **Title**: One-line summary
- **Body**: Detailed explanation (optional)

Building Documentation
======================

Building Sphinx Docs Locally
-----------------------------

.. code-block:: bash

   cd docs
   make html

The documentation is generated in ``docs/_build/html/``

Open ``index.html`` in a browser to view.

Rebuilding
----------

.. code-block:: bash

   make clean
   make html

Watching for Changes
--------------------

Use ``sphinx-autobuild`` for live reloading:

.. code-block:: bash

   pip install sphinx-autobuild
   sphinx-autobuild docs docs/_build/html

Then navigate to ``http://localhost:8000``

Performance Profiling
=====================

Using cProfile
--------------

.. code-block:: bash

   python -m cProfile -s cumulative main.py

Using Py-Spy
------------

For profiling a running application:

.. code-block:: bash

   pip install py-spy
   py-spy top -- python main.py

Useful Tools
============

**Code Formatting**:
   - ``black`` - Code formatter
   - ``autopep8`` - PEP8 formatter

**Linting**:
   - ``flake8`` - Style guide enforcement
   - ``pylint`` - Code analysis

**Testing**:
   - ``pytest`` - Testing framework
   - ``pytest-cov`` - Coverage reporting

**Documentation**:
   - ``sphinx`` - Documentation generator
   - ``sphinx-autobuild`` - Live reloading docs

**Version Control**:
   - ``gitk`` - Git GUI
   - ``lazygit`` - Terminal Git UI

**GPU Debugging**:
   - ``RenderDoc`` - OpenGL frame capture and debugging
   - ``GPU-Z`` - GPU monitoring

Next Steps
==========

- :doc:`contributing` - Contribute to the project
- :doc:`extending` - Extend with custom features
- :doc:`architecture` - Understand system design
