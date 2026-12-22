# Tweet IDs and Perspective API scores

This dataset accompanies a study of toxic content in Spanish tweets with LGBTQIA+ terms, posted on International Pride Day (June 28) every year from 2015 to 2025.

## Files

| File | Content | Tweets |
|---|---|---|
| `main_dataset.csv` | Spanish tweets with LGBTQIA+ terms | 590,906 |
| `benchmark_dataset.csv` | Spanish tweets from the same days with three common words (ser, todos, algo) | 636,552 |
| `validation_sample.csv` | Sample labeled by two human annotators | 400 |

`CODEBOOK.md` explains how the sample was labeled and `SAMPLE_DESIGN.md` how it was selected.

Each tweet appears only once in each file. There are 11,771 tweets that appear in both the Main and the Benchmark datasets, because they contain words from both searches.

## Columns

| Column | Meaning |
|---|---|
| `id` | ID of the tweet |
| `toxicity` | Perspective API score for TOXICITY, from 0 to 1 |
| `severe_toxicity` | Perspective API score for SEVERE_TOXICITY, from 0 to 1 |
| `identity_attack` | Perspective API score for IDENTITY_ATTACK, from 0 to 1 |
| `trans_subset` | Only in `main_dataset.csv`. It is 1 if the text of the tweet contains a term from the trans and gender-diverse keyword list, and 0 if it does not. It describes the words of the tweet and not its author |

The file `validation_sample.csv` also has these columns.

| Column | Meaning |
|---|---|
| `dataset` | Dataset of the tweet, `main` or `benchmark` |
| `group` | Group of the sample, according to the TOXICITY score |
| `toxicity_A`, `severe_toxicity_A`, `identity_attack_A` | Labels of annotator A (1 = yes, 0 = no) |
| `toxicity_B`, `severe_toxicity_B`, `identity_attack_B` | Labels of annotator B (1 = yes, 0 = no) |

In the study, a tweet is classified as toxic when its score is above 0.7.

Please read the column `id` as text. Programs such as Excel round long numbers and would change the IDs. In pandas, use `pd.read_csv(file, dtype={"id": str})`.

## Why the scores are included

Google has announced that Perspective API will close on December 31, 2026. After that date, the scores cannot be computed again with the same tool. We share the scores used in the study so that its results can still be checked.

## What is not included

To comply with the policy of X on content redistribution, the text of the tweets, the information about the authors and the numbers of likes and retweets are not included. They can be retrieved from X with the tweet IDs. Tweets that were deleted or made private are no longer available, and the numbers of likes and retweets may have changed since our collection.

## Coverage

Some searches of the Main Dataset did not return the first hours of June 28 (UTC). We estimate that around 3% of the tweets are missing. From 16:10 all the searches are complete in every year.

| Year | Keywords | Missing until |
|---|---|---|
| 2015 | lesbiana, marica, homofobia and the rest of the second block | 16:07 |
| 2018 | heterosexual, no binario and the rest of the fourth block | 08:43 |
| 2021 | Second block | 02:07 |
| 2022 | trans, homosexual and the rest of the first block, except gay | 13:42 |
| 2023 | First block | 10:19 for gay, 15:04 for the rest |

The Benchmark Dataset covers around eight minutes of each hour. In 2025, one of these minutes is missing in 19 of the 24 hours, and one minute is missing in 2022, 2023 and 2024.

The blocks of keywords are listed in the code of the study. The effect of these gaps is measured in the robustness check of the analysis.

## Year of each tweet

The year can be obtained from the ID, without access to X.

```python
import pandas as pd

df = pd.read_csv("main_dataset.csv", dtype={"id": str})
milliseconds = df["id"].astype("int64") // 2**22 + 1288834974657
df["year"] = pd.to_datetime(milliseconds, unit="ms").dt.year
```
