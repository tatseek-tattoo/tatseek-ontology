# Concepts and interpretation

The reference follows the published TatSeek taxonomy and machine vocabulary.
It explains current concepts rather than inventing a new tagging system.

## Keep axes separate

| Axis | Question | Example |
|---|---|---|
| `style` | What artistic language does it use? | Realism, Fine Line |
| `technique` | How is it made? | Dotwork, Hand-Poked |
| `subject` | What does it depict? | Rose, Wolf, Portrait |
| `placement` | Where is it on the body? | Forearm, Collarbone |
| `color` | What broad colour category applies? | Black & Grey |
| `mood` | What mood is annotated? | Dark, Cute |
| `size` | What size category applies? | Small, Medium |
| `detail` | How detailed is the work? | Simple, Complex |
| `ink` | Which ink colours are recorded? | Red, Blue |

The portable file also includes the live vocabulary's published scan axes:
`structure`, `coverage`, `look`, `density`, `colourful`, `realism`, `effect`,
`intent`, `one_sitting` and `lang`. Look up their actual codes in vocabulary.json.
For example `style:realism` is an artistic style, while the `realism` scan axis
describes a range from graphic to photorealistic appearance. Do not merge them.
Not every record has all of these annotations.

Style is not technique. Size is not detail. A piece can use several styles and
contain several subjects. A missing tag can mean an uncertain classification or
an attribute not checked in that record; it is not automatically a negative label.
Names are display labels; use published codes in API filters. Do not invent a
slug by lowercasing an arbitrary label or translation.

## Subject groups and leaves

Subjects have parent groups and, where published, child lists. `animals` is a
group and `wolf` is a more specific subject. A group filter includes its children;
the record need not carry the parent as a direct tag. Parent/child links express
the catalogue's grouping rules, not exhaustive biological or cultural truth.

Valid new codes without matching photos appear separately in the source response.
The portable export includes them in the corresponding axis and lists them in
`new_codes_without_photos`. Do not equate zero results with an invalid code.

## Composition: presence versus visual importance

An illustrative example (not an actual API record): wolf 60, moon 25, pine trees
15. All three can be present; their importance differs. A search for a dominant
wolf should prefer this over a tiny wolf decorating a larger moon.

`estimated_visual_share` is a rough visual-weight estimate in steps of five,
not a segmentation mask or measured image area. The provider defines tiers:
lead 50–100, major 25–49, supporting 10–24, accent 5–9. Below five is normally
omitted; subject elements from ten upwards ordinarily become tags. Do not assume
every arbitrary numeric value in a tier is an actual emitted share.

Confidence is separate from share. A 60% estimate can still be uncertain.
The current response may expose confidence labels such as `sure`, `likely` and
`unsure`; query filters such as `min_conf=high` have their own documented mapping.
Do not derive a query enum solely by copying the display label.

`main_subject` is the largest tagged subject, `main_style` the largest style, and
`main_element` the largest described element, which may not yet have a tag. Only
call something the main subject when its tier is `lead`; largest alone is not
enough. The API's `min_share`/`min_conf` filters operate on scanned compositions.

## Provenance and scan coverage

- `ai_scan`: image-based analysis. Shares remain estimates, not measured facts.
- `estimated_from_tags`: legacy composition inferred from tags/title rather than
  an image scan. Retain `estimated`, `basis` and `composition_version` context.
- `studio_form`: information entered through the studio workflow.

An old tags-only record can have a seemingly confident 100% legacy estimate.
That does not turn it into scanned evidence. A record with `scan.version` set to
`tags`, an older scan and a newer scan do not have interchangeable coverage.
Read the service's explanatory notes before interpreting a missing field as none.

Named characters, people, artworks and brands are entities, distinct from broad
subject groups. A Wikidata link, when supplied, identifies an entity; it does
not license the depicted material. Scene relations and visual descriptors add
context beyond a flat list of tags, but this release does not invent a formal
RDF relation graph or distribute internal recognition prompts.

## Other facts are not ontology certainties

Healed/fresh, cover-up, size and price data have their own evidence and unknown
states. Preserve nulls and source notes. Artist/studio attribution and source
page links remain essential when using annotations. Prices can be estimates;
ratings have an external source and recorded date. The vocabulary is not a
medical reference or a guarantee of the suitability of a tattoo or practitioner.

## Changing the vocabulary

Submit proposals with evidence and a clear distinction from existing codes.
Separate a synonym from a new subject and a wrong annotation from a missing
concept. A proposed change in GitHub is not automatically supported by the live
API. Snapshot updates should preserve old/new code mappings and provenance.

Sources: [taxonomy](https://tatseek.com/taxonomy/),
[machine vocabulary](https://tatseek.com/api/v1/vocabulary),
[composition and agent guide](https://tatseek.com/for-ai-agents/),
[methodology](https://tatseek.com/methodology/).
