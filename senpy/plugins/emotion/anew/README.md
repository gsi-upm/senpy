# emotion-anew plugin

This optional plugin uses the ANEW affective lexicon to estimate valence,
arousal, and dominance (VAD) for English or Spanish text.

## Install

The plugin code is included with Senpy. Install Senpy as described in the
[main README](https://github.com/gsi-upm/senpy#installation).

## Lexicon data

The lexicons are external resources and are not bundled with Senpy. The plugin
loads the dictionary for the requested language only.

For English, download
[ANEW2010All.txt](https://raw.githubusercontent.com/hcorona/SMC2015/master/resources/ANEW2010All.txt)
and place it at:

```text
$SENPY_DATA/Dictionary/ANEW2010All.txt
```

For Spanish, obtain the Spanish ANEW adaptation by Redondo et al. and place the
tab-separated file at:

```text
$SENPY_DATA/Dictionary/Redondo(2007).csv
```

You also need the NLTK `stopwords` resource. See the
[Senpy installation and testing instructions](https://github.com/gsi-upm/senpy#testing)
for setting `SENPY_DATA` and installing NLTK resources.

## Usage

The plugin accepts `language=en` or `language=es`. For example:

```text
/api/?algorithm=emotion-anew&language=en&input=I%20love%20Madrid
```

The response uses the [Onyx ontology](https://www.gsi.upm.es/ontologies/onyx/)
to represent emotion dimensions.
