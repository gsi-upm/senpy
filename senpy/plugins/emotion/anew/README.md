# emotion-anew plugin

This optional plugin estimates valence, arousal, and dominance (VAD) from the
ANEW affective lexicon for English or Spanish text.

## Install

The plugin code is included with Senpy. The ANEW dictionary itself is an
external resource: it is not included in this repository or distributed with
the package. When this plugin is installed, Senpy obtains its Pattern parser
dependency from the pinned upstream source specified in the plugin metadata.

If you have authorized access to the English `ANEW2010All.txt` file, place it
in the Senpy data directory at:

```text
$SENPY_DATA/Dictionary/ANEW2010All.txt
```

Alternatively, set the local path in
`senpy/plugins/emotion/anew/emotion-anew.senpy`:

```yaml
path_to_anew: /path/to/dependencies/ANEW2010All.txt
```

For Spanish, the plugin uses the Redondo adaptation at
`$SENPY_DATA/Dictionary/Redondo(2007).csv`. This file must be obtained
separately. You can set a different local path with `path_to_anew_es`.

The plugin loads the dictionary only when a request uses its language. If the
requested dictionary is missing, the plugin cannot analyze that language.
The automated tests check for external data before installing or testing this
optional plugin; when data are absent, they emit a warning and skip the
plugin-specific test.

## Usage

The plugin accepts `language=en` or `language=es`. For example:

```text
/api/?algorithm=emotion-anew&language=en&input=I%20love%20Madrid
```

The response uses the [Onyx ontology](https://www.gsi.upm.es/ontologies/onyx/)
to represent emotion dimensions.
