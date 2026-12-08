# LDA-topic-modeling

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24950413.svg)](https://doi.org/10.5281/zenodo.24950413)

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

## Acknowledgments

This script is adapted from topic-modeling teaching code by Dr. Dror Walter (Georgia State University), from whom the author learned the method. The author adapted it to the data and settings of the Parasocial Shielding chapter and added the command-line options. For Walter's own published topic-modeling methods, see Walter and Ophir (2019).

## References

- Blei, D. M., Ng, A. Y., & Jordan, M. I. (2003). Latent Dirichlet allocation. *Journal of Machine Learning Research, 3*, 993–1022. https://www.jmlr.org/papers/v3/blei03a.html
- Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830. https://jmlr.org/papers/v12/pedregosa11a.html
- Walter, D., & Ophir, Y. (2019). News frame analysis: An inductive mixed-method computational approach. *Communication Methods and Measures, 13*(4), 248–266. https://doi.org/10.1080/19312458.2019.1639145

## Citation

Gautreaux, R. J. (2026). *LDA-topic-modeling: Topic model for audience discourse themes* [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.24950413

GitHub's "Cite this repository" button gives other formats.

## License

MIT. See `LICENSE`.
