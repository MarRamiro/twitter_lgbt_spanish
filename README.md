# Toxic content in Spanish tweets with LGBTQIA+ terms, 2015 to 2025

Code for a study of toxic content in Spanish tweets posted on International Pride Day (June 28) every year from 2015 to 2025. The tweet IDs and their toxicity scores are available in Zenodo, [10.5281/zenodo.15488983](https://doi.org/10.5281/zenodo.15488983).

*Versión en español al final.*

## Reproduce the results

1. Install the requirements with `pip install -r requirements.txt`.
2. Download the CSV files from Zenodo and place them in `data/public/`.
3. Run `analysis.ipynb` for the main results and `validation.ipynb` for the human validation.

This reproduces the human validation and all the results on the prevalence of toxic content (RQ1). The analysis then stops at the results on visibility (RQ2), which also need the likes and retweets of each tweet. The policy of X does not allow us to share them. The notebook explains how to add them.

## Content

```
analysis.ipynb        statistics and figures of the paper
validation.ipynb      human validation of Perspective API
data/public/          files available in Zenodo, with the codebook of the human validation
data/private/         files that cannot be shared
results/              figures and statistics
data_creation/        how the data were created, in four steps
```

## How the data were created

These steps are not needed to reproduce the results. They are included to document the process.

| Step | What it does |
|---|---|
| `1_collect_tweets.py` | Collects the tweets with [Twitterapi.io](https://twitterapi.io/). Needs an API key |
| `2_clean_text.py` | Removes mentions, links and the # symbol from the text |
| `3_score_toxicity.py` | Scores the text with [Perspective API](https://perspectiveapi.com/). Google has announced that this service will close on December 31, 2026 |
| `4_prepare_data.ipynb` | Removes repeated tweets and creates the files shared in Zenodo |

## License

The code is available under the MIT License.

---

## Versión en español

Código de un estudio sobre contenido tóxico en tuits en español publicados el Día del Orgullo (28 de junio) de cada año entre 2015 y 2025.

**Para reproducir los resultados**

1. Instala las librerías con `pip install -r requirements.txt`.
2. Descarga los archivos CSV de [Zenodo](https://doi.org/10.5281/zenodo.15488983) y ponlos en `data/public/`.
3. Ejecuta `analysis.ipynb` para los resultados principales y `validation.ipynb` para la validación humana.

Así se obtienen la validación humana y todos los resultados sobre la presencia de contenido tóxico (RQ1). Los resultados sobre visibilidad (RQ2) necesitan también los likes y retuits, que la política de X no permite compartir. El notebook explica cómo añadirlos.

La carpeta `data_creation/` documenta cómo se crearon los datos y no hace falta ejecutarla.
