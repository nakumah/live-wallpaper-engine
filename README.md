# ActiveWallpaper

> An interactive OpenGL-based wallpaper engine for Windows that responds to keyboard input and ambient sound.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/downloads/)
[![Docs](https://img.shields.io/badge/Docs-Sphinx-green)](https://activewallpaper-docs.readthedocs.io)

## ✨ Features

- **🎨 Real-time Interactivity** - Visual effects respond instantly to keyboard input
- **🔊 Audio Visualization** - Real-time audio response from microphone
- **⚡ Hardware Accelerated** - OpenGL 3.3+ rendering for smooth performance
- **🎮 Interactive 3D Graphics** - Beautiful landscape animations
- **🔧 Highly Customizable** - Modify colors, effects, and behavior
- **📚 Comprehensive Documentation** - Full user and developer guides

## 🎯 Why?

This project was created to:
- **Learn OpenGL** - Practice modern graphics programming
- **Experiment** - Create an interactive visual experience
- **Have fun** - Just for the joy of building something cool!

## 🚀 Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/ActiveWallpaper.git
cd ActiveWallpaper

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run!
python main.py
```

### Usage

1. **Press keys** on your keyboard to create visual effects
2. **Speak or play music** near your microphone to trigger audio visualization
3. **Enjoy!** The wallpaper responds in real-time

For detailed instructions, see the [Getting Started](https://activewallpaper-docs.readthedocs.io/en/latest/user_guide/getting_started.html) guide.

## 📋 System Requirements

| Requirement | Minimum | Recommended |
|---|---|---|
| OS | Windows 10 | Windows 11 |
| Python | 3.8 | 3.11+ |
| GPU | OpenGL 3.3 | OpenGL 4.5+ |
| RAM | 2 GB | 4 GB+ |
| Microphone | Optional | Recommended |

## 📚 Documentation

Complete documentation is available:

- **[User Guide](docs/user_guide/)** - Installation, usage, and configuration
  - [Getting Started](https://activewallpaper-docs.readthedocs.io/user_guide/getting_started.html)
  - [Installation](https://activewallpaper-docs.readthedocs.io/user_guide/installation.html)
  - [Usage Guide](https://activewallpaper-docs.readthedocs.io/user_guide/usage.html)
  - [Configuration](https://activewallpaper-docs.readthedocs.io/user_guide/configuration.html)

- **[Developer Guide](docs/developer_guide/)** - Architecture and development
  - [Architecture Overview](https://activewallpaper-docs.readthedocs.io/developer_guide/architecture.html)
  - [Development Setup](https://activewallpaper-docs.readthedocs.io/developer_guide/setup.html)
  - [Contributing Guide](https://activewallpaper-docs.readthedocs.io/developer_guide/contributing.html)
  - [Extending the App](https://activewallpaper-docs.readthedocs.io/developer_guide/extending.html)

- **[API Reference](docs/api/)** - Code documentation
  - [Core Module](https://activewallpaper-docs.readthedocs.io/api/core.html)
  - [Models](https://activewallpaper-docs.readthedocs.io/api/models.html)
  - [Views](https://activewallpaper-docs.readthedocs.io/api/views.html)
  - [Controllers](https://activewallpaper-docs.readthedocs.io/api/controllers.html)

- **[FAQ](https://activewallpaper-docs.readthedocs.io/faq.html)** - Common questions
- **[Changelog](docs/changelog.rst)** - Version history

## 🏗️ Architecture

ActiveWallpaper uses a **Model-View-Controller** architecture:

```
User Input (Keyboard/Audio)
         ↓
   Controllers (Logic)
   ↙         ↖
Views         Models
(GUI)         (Data)
   ↖         ↙
   OpenGL Rendering
```

**Key Components:**

- **Views** (`views/`) - GUI and OpenGL rendering
- **Controllers** (`controllers/`) - Application logic
- **Models** (`models/`) - Landscape, nodes, camera
- **Core** (`core/`) - Keyboard/audio handling, utilities

See [Architecture Guide](https://activewallpaper-docs.readthedocs.io/developer_guide/architecture.html) for details.

## 🛠️ Development

### Setup Development Environment

```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dev dependencies
pip install -r requirements.txt
pip install pytest sphinx sphinx-rtd-theme myst-parser furo black flake8

# Run tests
pytest
```

### Building Documentation

The project uses **Sphinx** for documentation. Here are three ways to build it:

#### Option 1: Automatic (Easiest - Windows)
```bash
# Double-click this file from Windows Explorer
open_docs.bat
```
This will automatically build (if needed) and open the documentation in your browser.

#### Option 2: Command Line
```bash
cd docs
python -m sphinx -b html . _build/html
# Then open _build/html/index.html in your browser
```

#### Option 3: Live Reloading (Best for Writing Docs)
```bash
pip install sphinx-autobuild
sphinx-autobuild docs docs/_build/html
# Then open http://localhost:8000 in your browser
# Changes to .rst files will auto-rebuild
```

#### Documentation Structure
```
docs/
├── user_guide/        # User guides (installation, usage, configuration)
├── developer_guide/   # Developer guides (architecture, setup, contributing)
├── api/               # Auto-generated API documentation
├── conf.py            # Sphinx configuration
└── index.rst          # Documentation homepage
```

### Contributing

Contributions are welcome! See [Contributing Guide](docs/developer_guide/contributing.rst) for:
- How to report bugs
- How to suggest features
- How to submit code

### Code Style

- Follow PEP 8
- Use Google-style docstrings
- Include type hints
- Write tests for new features

```bash
# Format code
black .

# Check style
flake8 .
```

## 📸 Screenshots

![Screenshot](docs/_static/screenshot.png)

## 🔍 How It Works

### Keyboard Interaction

1. User presses a key
2. `KeyLoggerWorker` detects the input (runs in separate thread)
3. Signal is sent to `MainWindowController`
4. Controller calls `GLWidget.addNode()`
5. Visual node appears and fades over time

### Audio Visualization

1. `SoundListener` continuously monitors microphone
2. Audio amplitude is calculated in real-time
3. Signal with amplitude sent to controller (60 times per second)
4. Controller applies visual effects based on amplitude
5. Landscape responds to sound

### Rendering

1. Timer triggers frame update (60 FPS)
2. Models are updated (landscape animation, node aging)
3. OpenGL rendering pipeline:
   - Clear buffers
   - Set camera position
   - Render landscape
   - Render nodes
   - Swap buffers
4. Next frame begins

## 🐛 Troubleshooting

**Window won't appear?**
- Update GPU drivers
- Check OpenGL installation
- See [Installation Troubleshooting](https://activewallpaper-docs.readthedocs.io/user_guide/installation.html#troubleshooting-installation-issues)

**Audio not responding?**
- Check microphone permissions
- Verify microphone works in Windows Settings
- See [FAQ](https://activewallpaper-docs.readthedocs.io/faq.html)

**Low performance?**
- Close other applications
- Update GPU drivers
- Reduce frame rate (see Configuration)
- See [Performance Tips](https://activewallpaper-docs.readthedocs.io/user_guide/configuration.html#performance-optimization)

For more help, see the [FAQ](https://activewallpaper-docs.readthedocs.io/faq.html).

## 🎓 Learning Resources

This project is great for learning:

- **OpenGL with Python** - See views and models
- **Qt Framework (PySide6)** - See how GUI is built
- **Multi-threading** - Keyboard and audio run in separate threads
- **Graphics Math** - Camera, matrix transformations
- **Event-driven Programming** - Signal/slot architecture

## 📝 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! See [Contributing Guide](docs/developer_guide/contributing.rst).

## 🙏 Acknowledgments

- **PySide6** - Qt framework for GUI
- **PyOpenGL** - OpenGL bindings
- **NumPy** - Numerical computing
- **sounddevice** - Audio input
- **pynput** - Keyboard handling

## 📧 Contact

Questions or suggestions? Open an issue or start a discussion on GitHub!

## 🚦 Roadmap

- [ ] Windows native wallpaper integration
- [ ] Configuration GUI
- [ ] Additional visualization modes
- [ ] Cross-platform support
- [ ] Video export
- [ ] Plugin system

See [Changelog](docs/changelog.rst) for version history and planned features.

---

**Made with ❤️ for graphics enthusiasts and experimentation lovers**