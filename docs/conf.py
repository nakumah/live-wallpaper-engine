# Configuration file for the Sphinx documentation builder.

import os
import sys

# Add the parent directory to the path so we can import the package
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

project = 'ActiveWallpaper'
copyright = '2024, ActiveWallpaper Contributors'
author = 'ActiveWallpaper Contributors'
release = '1.0.0'

# -- General configuration ---
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.viewcode',
    'sphinx.ext.napoleon',
    'sphinx.ext.intersphinx',
    'myst_parser',
]

# Mock imports for platform-specific libraries that aren't available in CI
# These modules require Windows/GUI/audio libraries not available in GitHub Actions
autodoc_mock_imports = [
    'PySide6',
    'PySide6.QtWidgets',
    'PySide6.QtCore',
    'PySide6.QtGui',
    'PySide6.QtOpenGLWidgets',
    'PyOpenGL',
    'PyOpenGL.GL',
    'PyOpenGL.GLU',
    'OpenGL',
    'OpenGL.GL',
    'OpenGL.GLU',
    'pynput',
    'pynput.keyboard',
    'sounddevice',
    'numpy',
    'pandas',
]

# Napoleon settings for Google-style docstrings
napoleon_google_docstring = True
napoleon_numpy_docstring = False
napoleon_include_init_method = True
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = True
napoleon_use_admonition_for_examples = True
napoleon_use_admonition_for_notes = True
napoleon_use_admonition_for_references = False
napoleon_use_ivar = False
napoleon_use_param = True
napoleon_use_rtype = True
napoleon_preprocess_types = False
napoleon_type_aliases = None
napoleon_attr_annotations = True

# MyST configuration for Markdown support
source_suffix = {
    '.rst': None,
    '.md': 'myst-nb',
}

# Autodoc settings
autodoc_typehints = 'description'
autodoc_member_order = 'bysource'

# Intersphinx settings
intersphinx_mapping = {
    'python': ('https://docs.python.org/3', None),
}

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# -- Options for HTML output ---
html_theme = 'furo'
html_static_path = ['_static']
html_title = "ActiveWallpaper Documentation"
html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#07293E",
        "color-brand-content": "#2587B2",
    },
    "dark_css_variables": {
        "color-brand-primary": "#2587B2",
        "color-brand-content": "#55A0D6",
    },
}

# -- Options for LaTeX output ---
latex_elements = {
    'papersize': 'letterpaper',
    'pointsize': '10pt',
}

latex_documents = [
    ('index', 'ActiveWallpaper.tex', 'ActiveWallpaper Documentation',
     'ActiveWallpaper Contributors', 'manual'),
]

# -- Options for man page output ---
man_pages = [
    ('index', 'activewallpaper', 'ActiveWallpaper Documentation',
     ['ActiveWallpaper Contributors'], 1)
]

# -- Options for Texinfo output ---
texinfo_documents = [
    ('index', 'ActiveWallpaper', 'ActiveWallpaper Documentation',
     'ActiveWallpaper Contributors', 'ActiveWallpaper', 'Interactive OpenGL wallpaper engine for Windows', 'Miscellaneous'),
]
