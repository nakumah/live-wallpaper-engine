===========
Contributing
===========

Thank you for your interest in contributing to ActiveWallpaper! This guide explains how to contribute.

Code of Conduct
===============

Please be respectful and constructive in all interactions. This project welcomes contributions from everyone.

How to Contribute
=================

Reporting Bugs
--------------

Found a bug? Please report it on GitHub:

1. Go to `Issues <https://github.com/yourusername/ActiveWallpaper/issues>`_
2. Click "New Issue"
3. Provide:
   - Clear title describing the bug
   - Steps to reproduce
   - Expected vs. actual behavior
   - System information (Windows version, Python version, GPU)

**Bug Report Template**:

.. code-block:: markdown

   **Description**: Clear description of the bug

   **Steps to Reproduce**:
   1. ...
   2. ...
   3. ...

   **Expected**: What should happen

   **Actual**: What actually happens

   **Environment**:
   - Windows version: 10/11
   - Python version: 3.x
   - GPU: ...

Suggesting Features
-------------------

Have an idea? Share it!

1. Go to `Issues <https://github.com/yourusername/ActiveWallpaper/issues>`_
2. Click "New Issue"
3. Use the feature request template
4. Describe the use case and benefits

Submitting Code
===============

Setup
-----

1. Fork the repository on GitHub
2. Clone your fork locally:

   .. code-block:: bash

      git clone https://github.com/yourusername/ActiveWallpaper.git
      cd ActiveWallpaper

3. Add upstream remote:

   .. code-block:: bash

      git remote add upstream https://github.com/original/ActiveWallpaper.git

4. Create a feature branch:

   .. code-block:: bash

      git checkout -b feature/your-feature-name

Development Process
-------------------

1. **Make your changes**:
   - Follow code style guidelines (:doc:`setup`)
   - Add docstrings (Google format)
   - Add type hints
   - Write tests for new features

2. **Test your changes**:

   .. code-block:: bash

      pytest
      pytest --cov

3. **Commit your changes**:

   .. code-block:: bash

      git add .
      git commit -m "[type] Clear description

      Longer explanation if needed.
      Closes #issue_number"

4. **Push to your fork**:

   .. code-block:: bash

      git push origin feature/your-feature-name

5. **Create a Pull Request**:
   - Go to your fork on GitHub
   - Click "New Pull Request"
   - Fill out the PR template
   - Explain your changes clearly
   - Reference any related issues

Pull Request Guidelines
=======================

**What We Look For**:

- ✅ Code follows project style guidelines
- ✅ Changes are well-tested
- ✅ Docstrings are included (Google format)
- ✅ Type hints are used
- ✅ Commit messages are clear
- ✅ PR description is detailed

**PR Checklist**:

.. code-block:: markdown

   - [ ] Code follows style guidelines
   - [ ] Tests added/updated
   - [ ] Docstrings added (Google format)
   - [ ] Type hints included
   - [ ] Commit messages are clear
   - [ ] No breaking changes
   - [ ] Documentation updated

**Before Submitting**:

.. code-block:: bash

   # Format code
   black .

   # Check style
   flake8 .

   # Run tests
   pytest

   # Check documentation builds
   cd docs
   make html

Areas for Contribution
======================

**Good First Issues** (if labeled on GitHub):
   - Documentation improvements
   - Code cleanup
   - Bug fixes
   - Test coverage

**Intermediate Tasks**:
   - Feature implementation
   - Performance optimization
   - Refactoring

**Advanced Tasks**:
   - Architecture improvements
   - Major feature additions
   - Integration work

**Documentation**:
   - Improving guides
   - Adding examples
   - API documentation
   - Tutorials

Review Process
==============

After you submit a PR:

1. **Automated Checks**: GitHub Actions runs tests
2. **Code Review**: Maintainers review your code
3. **Feedback**: We may request changes
4. **Approval**: Once approved, your PR is merged

**Responding to Feedback**:

- Read comments carefully
- Ask clarifying questions if needed
- Make requested changes
- Push updates to your branch (automatically updates PR)
- Mention reviewers to request re-review

Tips for Successful Contributions
==================================

**Small, Focused PRs**:
   - Easier to review
   - Easier to merge
   - Easier to understand

**Clear Communication**:
   - Explain what and why
   - Ask questions if unclear
   - Be open to feedback

**Follow Conventions**:
   - Code style (see :doc:`setup`)
   - Git workflow
   - Communication norms

**Test Thoroughly**:
   - Add tests for new code
   - Test edge cases
   - Verify existing tests pass

Questions or Need Help?
=======================

- Check existing issues and discussions
- Ask in GitHub Discussions
- Review documentation (:doc:`../developer_guide/architecture`)
- Comment on related issues

Community
=========

ActiveWallpaper is built by its community. We appreciate all contributions, no matter how small!

**Contributors**:
   Thank you to all who have contributed code, documentation, bug reports, and ideas.

License
=======

By contributing, you agree your code will be licensed under the project's license (see :doc:`license`).

Next Steps
==========

- Read :doc:`setup` for development environment setup
- Check out :doc:`architecture` to understand the codebase
- Explore :doc:`extending` for ideas on what to build
