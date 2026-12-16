.. image:: img/header.png
   :width: 100%
   :target: https://senpy.gsi.upm.es

Senpy documentation
==================

**`Read the full Senpy documentation <https://senpy.readthedocs.io/en/latest/>`_**

Start with the `installation, plugins and testing guide <https://senpy.readthedocs.io/en/latest/current-usage.html>`_ or the `developer quickstart <https://senpy.readthedocs.io/en/latest/plugins-quickstart.html>`_.

.. image:: https://readthedocs.org/projects/senpy/badge/?version=latest
   :alt: Read the Docs build status
   :target: https://senpy.readthedocs.io/en/latest/
.. image:: https://badge.fury.io/py/senpy.svg
   :alt: PyPI version
   :target: https://pypi.org/project/senpy/
.. image:: https://github.com/gsi-upm/senpy/actions/workflows/publish.yml/badge.svg?branch=master
   :alt: GitHub publishing workflow
   :target: https://github.com/gsi-upm/senpy/actions/workflows/publish.yml
.. image:: https://img.shields.io/pypi/l/senpy.svg
   :alt: License
   :target: https://github.com/gsi-upm/senpy/blob/master/LICENSE.txt

Senpy lets you create sentiment analysis web services easily, fast and using a well known API.
As a bonus, Senpy services use semantic vocabularies (e.g. `NIF <http://persistence.uni-leipzig.org/nlp2rdf/>`_, `Marl <http://www.gsi.upm.es/ontologies/marl>`_, `Onyx <http://www.gsi.upm.es/ontologies/onyx>`_) and formats (turtle, JSON-LD, xml-rdf).

Have you ever wanted to turn your sentiment analysis algorithms into a service?
With Senpy, now you can.
It provides all the tools so you just have to worry about improving your algorithms:

`See it in action. <https://senpy.gsi.upm.es/>`_

Installation
------------
The stable version can be installed in three ways.

Through PIP
***********

.. code:: bash

   pip install -U --user senpy

   
Alternatively, you can use the development version:
 
.. code:: bash

   git clone https://github.com/gsi-upm/senpy
   cd senpy
   pip install --user .

If you want to install Senpy globally, use sudo instead of the ``--user`` flag.

Docker Image
************
Build the image or use the pre-built one: ``docker run -ti -p 5000:5000 gsiupm/senpy``.

To add custom plugins, add a volume and tell Senpy where to find the plugins: ``docker run -ti -p 5000:5000 -v <PATH OF PLUGINS>:/plugins gsiupm/senpy -f /plugins``


Compatibility
-------------

Senpy should run on any major operating system.
Its code is pure Python, and the only limitations are imposed by its dependencies (e.g., nltk, pandas).

Senpy reads installed plugin dependency metadata through Python's
``importlib.metadata`` API (with the ``importlib-metadata`` backport on Python
3.7). It does not require ``setuptools``' deprecated ``pkg_resources`` API,
so installing Senpy no longer requires pinning an older setuptools release.

Currently, the CI/CD pipeline tests the code on:

* GNU/Linux with Python versions 3.7+ (3.10+ recommended for all plugins)
* MacOS and homebrew's python3
* Windows 10 and chocolatey's python3

The latest PyPI package is verified to install on Ubuntu, Debian and Arch Linux.

If you have trouble installing Senpy on your platform, see `Having problems?`_.

Developing
----------

Running/debugging
*****************
This command will run the senpy container using the latest image available, mounting your current folder so you get your latest code:

.. code:: bash


    # Python 3.5
    make dev
    # Python 2.7
    make dev-2.7

Building a docker image
***********************

.. code:: bash


    # Python 3.5
    make build-3.5
    # Python 2.7
    make build-2.7

Testing
*******

.. code:: bash


    python -m pip install -r requirements.txt -r test-requirements.txt
    python -m pytest

``test-requirements.txt`` includes the ``noop`` package used by the plugin
installation test. Some optional plugins require external or licensed data.
The test suite skips an optional plugin's plugin-specific test when its required
resource is absent; the core tests still run. ANEW dictionaries, DepecheMood, and WNAffect data are not bundled. The
ANEW plugin README explains how to configure a locally available dictionary.
Tests check for external plugin resources before installing those optional
plugins; when a required file is absent, they emit a warning and skip that
plugin-specific test. NLTK resources must be installed in a user-owned data
directory and made available through ``NLTK_DATA`` when required.

The CI job also installs ``extra-requirements.txt`` before running the suite.

Releasing to PyPI
*****************

Stable releases use plain semantic-version tags such as ``1.1.1`` (without a
``v`` prefix). Pushing a version tag to GitHub runs
``.github/workflows/publish.yml``: the workflow runs the test suite, builds
the source archive and wheel, publishes them to PyPI, and verifies that the
tagged version can be installed.

Before the first release through GitHub, configure PyPI Trusted Publishing for
the existing ``senpy`` project with owner ``gsi-upm``, repository ``senpy``,
workflow ``publish.yml``, and GitHub environment ``pypi``. In GitHub
repository settings, create the ``pypi`` environment and require maintainer
approval before its deployment. No PyPI API token is stored in GitHub.

GitLab continues to build and publish the Docker images on tags. It no longer
uploads the Python package to PyPI or performs the delayed PyPI installation
check; those steps are handled by the GitHub workflow.

Running
*******
This command will run the senpy server listening on localhost:5000

.. code:: bash


    # Python 3.5
    make run-3.5
    # Python 2.7
    make run-2.7

Usage
-----

However, the easiest and recommended way is to just use the command-line tool to load your plugins and launch the server.

.. code:: bash


   senpy

or, alternatively:

.. code:: bash


    python -m senpy


This will create a server with any modules found in the current path.
For more options, see the `--help` page.

Alternatively, you can use the modules included in Senpy to build your own application.

Deploying on Heroku
-------------------
Use a free heroku instance to share your service with the world.
Just use the example Procfile in this repository, or build your own.


For more information, see the `Senpy documentation <https://senpy.readthedocs.io/en/latest/>`_.


Python 2.x compatibility
------------------------

Keeping compatibility between python 2.7 and 3.x is not always easy, especially for a framework that deals both with text and web requests.
Hence, starting February 2019, this project will no longer make efforts to support python 2.7, which will reach its end of life in 2020.
Most of the functionality should still work, and the compatibility shims will remain for now, but we cannot make any guarantees at this point.
Instead, the maintainers will focus their efforts on keeping the codebase compatible across different Python 3.3+ versions, including upcoming ones.
We apologize for the inconvenience.


Having problems?
----------------

Please, file a new issue `on GitHub <https://github.com/gsi-upm/senpy/issues>`_ including enough details to reproduce the bug, including:

* Operating system
* Version of Senpy (or docker tag)
* Installed libraries
* Relevant logs
* A simple code example

Acknowledgement
---------------
This development has been partially funded by the European Union through the MixedEmotions Project (project number H2020 655632), as part of the `RIA ICT 15 Big data and Open Data Innovation and take-up` programme.


.. image:: img/me.png
    :target: http://mixedemotions-project.eu
    :height: 100px
    :alt: MixedEmotions Logo

.. image:: img/eu-flag.jpg
    :height: 100px
    :target: http://ec.europa.eu/research/participants/portal/desktop/en/opportunities/index.html
