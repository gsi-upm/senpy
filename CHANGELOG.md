# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.7] - 2026-12-14

### Fixed
* Remove a VCS dependency URL from PyPI extras metadata and keep it in the optional ANEW plugin metadata.

## [1.2.6] - 2026-12-14

### Fixed
* Correct the README reStructuredText title underline so PyPI accepts the package metadata.

## [1.2.5] - 2026-12-14

### Changed
* Configure English and Spanish ANEW dictionaries through local paths, without distributing the lexicon.

### Fixed
* Check for optional plugins' external test resources before installing them; emit a warning and skip the plugin test when resources are absent.
* Remove the unavailable ANEW download from CI.

## [1.2.4] - 2026-12-14

### Changed
* Update the optional analysis dependencies to a current pandas 2.x release range.

### Fixed
* Load the requested ANEW language dictionary on demand, so the English plugin does not require the separate Spanish data file.
* Prepare the English ANEW lexicon in CI and skip optional plugin-specific tests only when their external data files are unavailable.
* Replace outdated README links and update testing instructions.

## [1.2.3] - 2026-12-14

### Fixed
* Constrain NumPy below 2 for the optional evaluation dependencies, avoiding the binary incompatibility between pandas 2.1.1 and NumPy 2.

## [1.2.1] - 2026-12-14

### Fixed
* Initialize temporary test data paths in a workflow step, so the tagged release can run its tests, build, and PyPI publication jobs.

## [1.2.0] - 2026-12-14

### Added
* Bundled code for additional community plugins; plugins that need external or licensed resources document how to obtain them.
* A strict startup mode and optional-plugin handling, plus a shelf option for ignoring pickling errors.

### Changed
* Resolve plugin requirements with `importlib.metadata` and PEP 508 specifiers.
* Select the data directory from the explicit argument, `SENPY_DATA`, or current directory, in that order.
* Update WordNet-Affect resource lookup for local WordNet 1.6 data and current NLTK validation.
* Document the external DepecheMood and WordNet-Affect resources and their setup.

### Removed
* Replace the `--only-install`, `--only-test`, and `--only-list` flags with `--no-run` and the corresponding install, test, and dependency options.

## [Unreleased]
### Added
* The code of many senpy community plugins have been included by default. However, additional files (e.g., licensed data) and/or installing additional dependencies may be necessary for some plugins. Read each plugin's documentation for more information.
* `--strict` flag, to fail and not start when a 
* `optional` attribute in plugins. Optional plugins may fail to load or activate but the server will be started regardless, unless running in strict mode
* Option in shelf plugins to ignore pickling errors
### Removed
* `--only-install`, `--only-test` and `--only-list` flags were removed in favor of `--no-run` + `--install`/`--test`/`--dependencies`
### Changed
* data directory selection logic is slightly modified, and will choose one of the following (in this order): `data_folder` (argument), `$SENPY_DATA` or `$CWD`
* Installed plugin requirements are checked with `importlib.metadata` and PEP 508 specifiers instead of the deprecated `pkg_resources` API. Setuptools no longer needs to be pinned below version 81.
* The optional WordNet-Affect plugin locates its local WordNet 1.6 data through NLTK's configured data paths, including with current NLTK path validation.

## [1.0.6]
### Fixed
* Plugins now get activated for testing
## [1.0.1]
### Added
* License headers
* Description for PyPI (setup.py)

### Changed
* The evaluation tab shows datasets inline, and a tooltip shows the number of instances
* The docs should be clearer now

## [1.0.0]
### Fixed
* Restored hash changing function in `main.js`

## 0.20

### Added
* Objects can control the keys that will be used in `serialize`/`jsonld`/`as_dict` by specifying a list of keys in `terse_keys`.
e.g.
```python
>>> class MyModel(senpy.models.BaseModel):
...   _terse_keys = ['visible']
...   invisible = 5
...   visible = 1
...
>>> m = MyModel(id='testing')
>>> m.jsonld()
{'invisible': 5, 'visible': 1, '@id': 'testing'}
>>> m.jsonld(verbose=False)
{'visible': 1}
```
* Configurable logging format.
* Added default terse keys for the most common classes (entry, sentiment, emotion...).
* Flag parameters (boolean) are set to true even when no value is added (e.g. `&verbose` is the same as `&verbose=true`).
* Plugin and parameter descriptions are now formatted with (showdown)[https://github.com/showdownjs/showdown].
* The web UI requests extra_parameters from the server. This is useful for pipelines. See #52
* First batch of semantic tests (using SPARQL)
* `Plugin.path()` method to get a file path from a relative path (using the senpy data folder)

### Changed
* `install_deps` now checks what requirements are already met before installing with pip.
* Help is now provided verbosely by default
* Other outputs are terse by default. This means some properties are now hidden unless verbose is set.
* `sentiments` and `emotions` are now `marl:hasOpinion` and `onyx:hasEmotionSet`, respectively.
* Nicer logging format
* Context aliases (e.g. `sentiments` and `emotions` properties) have been replaced with the original properties (e.g. `marl:hasOpinion` and `onyx:hasEmotionSet**), to use aliases, pass the `aliases** parameter.
* Several UI improvements
  * Dedicated tab to show the list of plugins
  * URLs in plugin descriptions are shown as links
  * The format of the response is selected by clicking on a tab instead of selecting from a drop-down
  * list of examples
  * Bootstrap v4
* RandEmotion and RandSentiment are no longer included in the base set of plugins
* The `--plugin-folder` option can be used more than once, and every folder will be added to the app.

### Deprecated
### Removed
* Python 2.7 is no longer test or officially supported
### Fixed
* Plugin descriptions are now dedented when they are extracted from the docstring.
### Security

