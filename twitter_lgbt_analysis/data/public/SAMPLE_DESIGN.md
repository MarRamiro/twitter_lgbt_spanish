# Human Validation Sample

The validation sample contains 400 tweets, 200 from the Main Dataset and 200 from the Benchmark Dataset. Within each dataset, tweets were divided into five groups according to their Perspective TOXICITY score, and tweets were drawn at random within each group. This gives more weight to high scores than a simple random sample, so that toxic tweets, which are otherwise rare, are well represented. It also includes many tweets close to the 0.7 threshold used in the paper.

## Groups by TOXICITY score

| Group | TOXICITY score | Main | Benchmark | Total |
| :- | :- | -: | -: | -: |
| clean | below 0.30 | 35 | 35 | 70 |
| lowmid | 0.30 to 0.50 | 35 | 35 | 70 |
| ambiguous | 0.50 to 0.70 | 45 | 45 | 90 |
| toxic_border | 0.70 to 0.85 | 45 | 45 | 90 |
| toxic_high | 0.85 or above | 40 | 40 | 80 |
| **Total** | | **200** | **200** | **400** |

Each group includes its lower limit and excludes its upper limit. The groups were made before repeated tweets were removed. The copies of a tweet can have slightly different scores, and one tweet falls just outside its group for this reason.

## Tweets by year

| Year | Main | Benchmark | Total |
| :- | -: | -: | -: |
| 2015 | 11 | 6 | 17 |
| 2016 | 5 | 12 | 17 |
| 2017 | 11 | 14 | 25 |
| 2018 | 17 | 19 | 36 |
| 2019 | 19 | 16 | 35 |
| 2020 | 35 | 25 | 60 |
| 2021 | 20 | 12 | 32 |
| 2022 | 19 | 25 | 44 |
| 2023 | 22 | 27 | 49 |
| 2024 | 22 | 31 | 53 |
| 2025 | 19 | 13 | 32 |
| **Total** | **200** | **200** | **400** |

All tweets were posted on June 28 of the corresponding year.

## Annotation

Two annotators labeled the 400 tweets independently, following `CODEBOOK.md`. In the sheet of annotator B, the columns for severe toxicity and identity attack had been exchanged from row 51 onward. This was corrected before the analysis.
