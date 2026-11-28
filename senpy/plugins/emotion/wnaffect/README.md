# WordNet-Affect plugin

This optional plugin maps English text to anger, fear, disgust, joy, and sadness using WordNet-Affect. The plugin uses the WordNet-Affect 1.1 synset offsets with WordNet 1.6. The data are not included in Senpy and must be downloaded separately.

## Install the data

From the Senpy repository root, run these commands on Linux or macOS (or download the same files into the paths shown on Windows):

```bash
mkdir -p senpy/plugins/emotion/wnaffect/data
wget -O senpy/plugins/emotion/wnaffect/data/a-hierarchy.xml \
  https://raw.githubusercontent.com/dmeoli/WNAffect/master/src/main/resources/a-hierarchy.xml
wget -O senpy/plugins/emotion/wnaffect/data/a-synsets.xml \
  https://raw.githubusercontent.com/larsmans/wordnet-domains-sentiwords/master/wn-domains/wn-affect-1.1/a-synsets.xml
wget -O /tmp/wn16.unix.tar.gz \
  https://wordnetcode.princeton.edu/1.6/wn16.unix.tar.gz
tar -xzf /tmp/wn16.unix.tar.gz -C senpy/plugins/emotion/wnaffect/data
mv senpy/plugins/emotion/wnaffect/data/wordnet-1.6 \
  senpy/plugins/emotion/wnaffect/data/wordnet1.6
python -m nltk.downloader stopwords wordnet averaged_perceptron_tagger averaged_perceptron_tagger_eng
```

The hierarchy file from the DMeoli repository contains the `sympathy` category referenced by the plugin's hierarchy. The synset file comes from WordNet-Affect 1.1 and is paired with WordNet 1.6. The DMeoli repository's `a-synsets-30.xml` is for WordNet 3.0 and is not a drop-in replacement for `a-synsets.xml` here. The DMeoli repository is GPL-3.0 licensed. Senpy does not bundle these external data files; review each source's terms before redistributing downloaded resources.

NLTK checks that downloaded data directories are not writable by other users. On a shared Linux or macOS machine, make the local data directory private (for example, `chmod -R go-w senpy/plugins/emotion/wnaffect/data`) and set `NLTK_DATA` to a user-owned directory containing the NLTK corpora.

## Test and use

After installing the data and the Python requirements, run the Senpy test suite from the repository root:

```bash
python -m pip install -r requirements.txt -r test-requirements.txt
python -m pytest
```

To start Senpy with custom plugins, mount the plugin directory in the container:

```bash
docker run -p 5000:5000 -v ./senpy/plugins:/plugins gsiupm/senpy -f /plugins
```

The plugin accepts English (`en`) input. Its output follows Senpy's standard response format and uses the Onyx emotion ontology.
