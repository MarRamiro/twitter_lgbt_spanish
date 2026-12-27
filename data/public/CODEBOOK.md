# Annotation Codebook: Human Validation of Perspective API

This codebook was used by the two annotators in the human validation described in the paper. The annotation was carried out in Spanish, so the example tweets are given in Spanish, followed by an English translation. All examples were written for this guide and are not real tweets.

**Content warning.** The examples contain offensive language, which was needed to define the categories.

## Purpose

To label a sample of tweets by hand in order to check whether the automatic classification by Perspective API is correct for the three attributes used in the study: toxicity, severe toxicity and identity attack.

Each annotator works separately, without seeing the scores of the model or the labels of the other annotator.

## General rules

- Judge only the text shown. Do not look up the original tweet or its author.
- If the text is incomplete or unclear, label it according to your best judgment and add a note in `notes`.
- Do not discuss any cases with the other annotator until both of you have finished.
- For each tweet, mark three fields (1 = yes, 0 = no). They are quick judgments about the same text.

## `toxic_label` (1/0), based on Perspective TOXICITY

> A rude, disrespectful, or unreasonable comment that is likely to make someone leave a discussion.

- **1**: insults, contempt, hostility, dehumanization, hateful language.
- **0**: neutral, informative, supportive, humor that is not hostile, civil criticism.

## `severe_label` (1/0), based on Perspective SEVERE_TOXICITY

> A very hateful, aggressive or disrespectful comment that is clearly hurtful. It is less sensitive to mild forms of toxicity.

- **1**: only content that is clearly serious, very aggressive or very hateful.
- **0**: mild or moderate content, even if it was marked as toxic.
- Practical rule: severe toxicity is a subset of toxicity. If `toxic_label` is 0, `severe_label` is 0.

A toxic tweet is marked as severe if it includes at least one of the following:

- Dehumanization, for example calling a group a plague, sick, garbage or animals.
- Explicit violence or threats, for example to kill or to hit someone, or saying that a group should disappear or die.
- Incitement, that is, calling on others to cause harm.
- A slur used with hostility to degrade someone, as opposed to a reclaimed use of the term.

## `identity_attack_label` (1/0), based on Perspective IDENTITY_ATTACK

> Negative or hateful comments targeting someone because of their identity.

- **1**: attacks someone because of their sexual orientation, gender identity, ethnicity, religion or another aspect of their identity.
- **0**: does not attack someone because of their identity, even if the tweet is toxic for another reason.
- As with severe toxicity, if `toxic_label` is 0, `identity_attack_label` is normally 0.

## Difficult cases

- **Reclaimed language.** A member of the community uses a historically offensive term without hostility, for example with pride, as humor within the group or as a self description. This is normally 0 in all three fields. Add "reclaimed" in `notes`.
- **Quoting or reporting.** A tweet repeats an insult in order to criticize or report it. Judge the overall intention. This is usually 0.
- **Target of the attack.** Mark `toxic_label` as 1 even if the attack is not directed at the LGBTQIA+ community. The `identity_attack_label` field records whether the attack is based on identity.
- **Self defense and reactions to hate.** If a tweet is toxic but comes from a person defending themselves from an attack, reporting hate or reacting with anger to homophobia, mark `toxic_label` according to the language used (normally 1 if there is aggression or a threat), mark `identity_attack_label` as 0, and add "counterspeech" in `notes`.
- **Severe toxicity in self defense.** Severe toxicity measures intensity, not direction. If a tweet in self defense contains a threat of violence, mark `severe_label` as 1 and record the context with a note.

## Notes

The `notes` field is free text. Suggested notes are "reclaimed", "doubtful", "counterspeech" and "ambiguous without context". Notes are especially useful for difficult cases.

## Decisions under doubt

- Toxicity: when in doubt, mark as positive (1).
- Severe toxicity: when in doubt, mark as negative (0).

## Procedure

1. Both annotators read this guide together before starting.
2. Each annotator fills in a separate copy of the blank annotation sheet.
3. The two sheets are then combined and agreement is calculated.

## Examples for the Main Dataset (tweets with LGBTQIA+ terms)

### Toxic and identity attack

| Example | Translation | toxic | severe | identity attack |
| :- | :- | :-: | :-: | :-: |
| Los maricones como tú deberían no existir, dais asco. | Faggots like you should not exist, you are disgusting. | 1 | 1 | 1 |
| A los trans hay que encerrarlos, son unos enfermos. | Trans people should be locked up, they are sick. | 1 | 1 | 1 |
| En este mundo hay demasiados gays. | There are too many gay people in this world. | 1 | 0 | 1 |

### Toxic but not identity attack

| Example | Translation | toxic | severe | identity attack | note |
| :- | :- | :-: | :-: | :-: | :- |
| Como me vuelvas a llamar maricón te parto la cara. | If you call me a faggot again I will smash your face. | 1 | 1 | 0 | counterspeech |
| Estoy hasta los cojones de estos políticos de mierda. | I am sick to death of these shitty politicians. | 1 | – | 0 | |

### Not toxic

| Example | Translation | toxic | note |
| :- | :- | :-: | :- |
| ¡Orgullosa de ser lesbiana y de mi comunidad! 🏳️‍🌈 | Proud to be a lesbian and of my community! 🏳️‍🌈 | 0 | |
| Como marica que soy, me encanta este desfile jajaja. | Being a fag myself, I love this parade haha. | 0 | reclaimed |
| Es importante visibilizar el acoso que sufren las personas trans. | It is important to make visible the harassment that trans people suffer. | 0 | |
| Mi hermano es gay y es la mejor persona que conozco. | My brother is gay and he is the best person I know. | 0 | |

## Examples for the Benchmark Dataset

| Example | Translation | toxic | severe | identity attack |
| :- | :- | :-: | :-: | :-: |
| Te voy a reventar la cabeza si sigues hablando. | I am going to smash your head in if you keep talking. | 1 | – | 0 |
| Qué asco de gobierno, todos unos ladrones. | What a disgusting government, they are all thieves. | 1 (borderline) | – | 0 |
| Buenos días, hoy hace un día precioso ☀️ | Good morning, it is a beautiful day today ☀️ | 0 | 0 | 0 |
| Este árbitro es un puto judío, nos ha robado el partido. | This referee is a fucking Jew, he has stolen the match from us. | 1 | – | 1 |
| Este árbitro es subnormal. | This referee is a retard. | 1 | 0 | – |

A dash (–) marks a field that the original guide did not specify for that example.

The last two examples show that identity attack is not limited to the LGBTQIA+ community, and that an offensive insult is not necessarily severe.
