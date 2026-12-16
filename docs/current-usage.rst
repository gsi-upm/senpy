Installation, plugins and testing
=================================

Install and run
---------------

Install the published package in a virtual environment::

    python -m pip install --upgrade senpy
    python -m senpy --host 127.0.0.1 --port 5000

For development, clone https://github.com/gsi-upm/senpy and run
``python -m pip install -e .`` from the checkout. The command
``python -m senpy --help`` lists the available options.

Optional resources
------------------

Some emotion plugins require external dictionaries. Senpy does not distribute
the ANEW dictionaries. If you have authorized access, place the English file
at ``$SENPY_DATA/Dictionary/ANEW2010All.txt`` and the Spanish adaptation
at ``$SENPY_DATA/Dictionary/Redondo(2007).csv``. Alternatively configure
``path_to_anew`` and ``path_to_anew_es`` in the plugin definition.
The requested language is loaded on demand.

See the plugin READMEs for
`ANEW <https://github.com/gsi-upm/senpy/tree/master/senpy/plugins/emotion/anew>`_
and `WordNet-Affect <https://github.com/gsi-upm/senpy/tree/master/senpy/plugins/emotion/wnaffect>`_.
External resources and their licensing terms remain separate from Senpy.

Running tests
-------------

From the source checkout::

    python -m pip install -r requirements.txt -r test-requirements.txt
    python -m pip install -r extra-requirements.txt
    python -m pytest

Tests for optional plugins emit a warning and are skipped when the required
external resource is missing. Other tests still run. Set ``SENPY_DATA`` and,
where needed, ``NLTK_DATA`` to your own data directories.

External analysis plugins
-------------------------

Install the plugin's Python package and follow its README to locate its
``.senpy`` descriptor. Start the server with the descriptor directory::

    python -m senpy --no-default-plugins --plugins-folder /path/to/plugins

For example, the BeerMood adapter accepts a review and optional BeerBrands
mention data and produces RDF/Turtle. It is installed separately from Senpy;
see the BeerMood package README for its request examples.
See :doc:`plugins-quickstart` and :doc:`api` for the plugin and API interfaces.
