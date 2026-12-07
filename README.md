# LDA-topic-modeling

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24950414.svg)](https://doi.org/10.5281/zenodo.24950414)

Latent Dirichlet Allocation (LDA) topic model used to surface audience discourse themes in the pilot analysis for:

> Gautreaux, R. J. (forthcoming). Parasocial shielding: A computational analysis of audience defense in celebrity controversy. In *Para-Social Media: A New Era of Parasocial Interaction and Media Evolution*. Lexington Books.

## What it does

`lda_topics.py`:

1. Cleans each post (removes URLs and non-letter characters, lowercases).
2. Builds a bag-of-words matrix with scikit-learn's `CountVectorizer` (English stop words, `max_df=0.8`, `min_df=5`).
3. Fits a 4-topic LDA model (`random_state=42`).
4. Prints the 10 highest-weighted terms for each topic.

The defaults match the settings used in the chapter. Topic labels are interpretive and should be assigned by reading the terms alongside sample posts.

## Usage

```
pip install -r requirements.txt
python lda_topics.py posts.csv
python lda_topics.py posts.csv --text-column text --topics 4
```

## Data

The posts analyzed in the chapter are not included here, because platform terms restrict redistributing post content. Researchers who want to replicate the analysis can contact the author.

## Related

- [Detecting-PSI](https://github.com/RyanGautreaux/Detecting-PSI): lexicon-based detection of parasocial, fandom, and shielding cues, used in the same chapter.

## Citation

Gautreaux, R. J. (2026). *LDA-topic-modeling: Topic model for audience discourse themes* (Version 1.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.24950414

GitHub's "Cite this repository" button gives other formats.

## License

MIT. See `LICENSE`.
