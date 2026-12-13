# LivesOfScripture.org — Project Instructions

## Scope

This document is the project-wide source of truth for content, architecture,
data, build, and contribution conventions across the repository.

## Project Overview

Build a static GitHub Pages website profiling every person named in the Bible —
patriarchs, judges, kings, prophets, apostles, and everyone else Scripture
names, from Adam to the closing chapters of Revelation. This is a **sibling
site to Lives of Faith** (livesoffaith.org, historical Christians from church
history onward) — same spirit and design language, different scope: this site
covers the biblical text itself, not post-biblical Christian history.

The site serves worship leaders, Bible teachers, and families who want a
reliable reference for who's who in Scripture, how everyone connects by
genealogy and relationship, and what each person's story reveals about God's
redemptive plan.

Domain: **LivesOfScripture.org** (name chosen 2026-07-30; domain purchased by
Andrew 2026-07-30).

---

## Absolute Content Rules

These carry over from Lives of Faith with adaptations for the fact that every
subject here is a biblical figure, not a post-biblical Christian.

### Theological Requirements
- Every full-entry story must point to **Christ** — but the framing differs by
  testament. Old Testament figures are not evangelistically "converted"; per
  Romans 4 and Hebrews 11, they are justified by faith in God's promise,
  looking forward to the Messiah not yet come. New Testament figures relate to
  Christ's accomplished work directly. Both are salvation by grace through
  faith, not by works — but say so in the terms Scripture itself uses for that
  person, not by anachronistically describing an Abraham or a Ruth as
  "converting" the way a Reformation figure does.
- No hero-worship or hagiography — and unlike the historical-figures site,
  this cuts a specific direction here: **Scripture itself does not sanitize
  its own heroes.** David's adultery and murder, Solomon's idolatry, Noah's
  drunkenness, Abraham's deception of Pharaoh, Peter's denial, Jonah's
  rebellion — these are not scandals to flag or footnote, they are the text.
  Tell the story the way Scripture tells it. Omitting a person's documented
  sin to make them look better is a worse error here than including it.
- Tone is reverent, instructive, and worshipful — never sensational, even when
  the material (Judges, for instance) is dark.

### Doctrinal Position (decided 2026-08-06)

All content — full-entry stories and especially `devotionals` (see the
Coverage and Two-Tier Depth section below; `christ_connections`, formerly
named here too, was retired 2026-08-09) — should be written from the
perspective of **conservative
evangelical theology in the Open Brethren (Plymouth Brethren / Gospel Hall)
tradition**. Key commitments to write consistently with:
- The authority and sufficiency of Scripture.
- Salvation by grace through faith in Christ alone.
- **"Once saved, always saved"** — a believer's security in Christ does not
  depend on their ongoing performance. Concretely: avoid any phrasing that
  implies salvation itself is repeatedly lost and re-given (e.g. never write
  something like "I need You to save me again and again" — that reads as
  losable salvation). Ongoing sin after conversion should be framed as a
  believer's continued need of God's **grace**, not a need to be re-saved —
  e.g. Noah's devotional was corrected 2026-08-06 to "I need Your grace
  again and again, every day," which is the right pattern to reuse.
- A plain-reading/dispensational approach to Bible interpretation.
- Believer's (not infant) baptism by immersion.
- Weekly congregational Breaking of Bread/Communion.
- A plurality of local elders rather than a single ordained clergy.
- Simplicity and lay-led worship — avoid sacramentalism, liturgical
  formality, and denominational/clergy hierarchy language.
- Strong emphasis on personal Bible study, missions, evangelism, and
  discipleship.

Content should stay Christ-centered and accessible to lay readers, including
ESL audiences and families — same plain-language instinct already governing
`devotionals` voice/length (see the JSON Schema section and
`_build/`-adjacent devotional pilot notes for the current house style).

### Factual Accuracy
- Primary source is **the biblical text itself** (see Bible Version Handling
  below), not Wikipedia. Wikipedia and standard public-domain Bible
  dictionaries (Easton's Bible Dictionary, Smith's Bible Dictionary, ISBE)
  may supplement for historical/cultural background, never to add narrative
  content Scripture doesn't state.
- Do not import extra-biblical legend as fact. Post-biblical Jewish or church
  tradition about a person (e.g. traditions about apostles' later ministry
  and deaths, rabbinic elaborations on patriarchs) may be *mentioned as
  tradition, explicitly labeled as such* — never stated as confirmed fact.
  Same policy as Lives of Faith's hymn-legend handling (see "A Mighty
  Fortress" pattern in that project).
- If a fact is uncertain or disputed (authorship, dating, identification —
  e.g. "the beloved disciple," Junia's status as an apostle, the identity of
  the "sons of God" in Genesis 6), state that it's disputed rather than
  picking a side silently.

### Inclusion
- Cover the whole canon — Old and New Testament, all named individuals,
  not weighted toward Gospels/famous-name figures.
- No exclusion-by-denomination checklist is needed here (nobody in Scripture
  belongs to a post-biblical movement), but flag **interpretive** disputes
  the same way the historical-figures site flags theological ones — e.g.
  identification questions, chronology disputes, or a figure whose portrayal
  differs sharply across Christian traditions.

---

## Coverage and Two-Tier Depth

Unlike Lives of Faith (every entry gets full treatment), most of the ~3,000
named individuals in Scripture are single-verse genealogy mentions with no
narrative to tell. Two tiers:

### Full entries
For narratively-documented figures — enough text in Scripture to support two
description fields (decided 2026-08-01, superseding the earlier three-field
draft below): `adult_story` and `family_friendly_summary` — no separate
`family_story` field. Gets: those two descriptions plus `devotionals`
(added 2026-08-05, formalized here 2026-08-09, see below), image, memorials
(if any — see note below), significant events, connections/genealogy edges,
quiz questions.

**`adult_story`** (target ~200 words, **250 words max**, length revised
2026-08-03): the full-length treatment, keeping Scripture's own honesty
about a person's documented sin per the Theological Requirements above —
this is where family/relationship context belongs too, folded into the
narrative rather than a separate field.

**`family_friendly_summary`** (decided 2026-07-30, length revised
2026-08-01, target revised 2026-08-03 to ~100 words, **150 words max**):
written for an 8-and-up reading level — a short paragraph now, not a single
sentence. It is an age-calibrated retelling, not a sanitized replacement: it
can be honest in general terms ("David made big mistakes but always turned
back to God") without spelling out adult content (adultery, murder, sexual
sin, graphic violence) that isn't appropriate to hand an 8-year-old. Full
entries only — stub entries have no story to summarize.

**`devotionals`** (added 2026-08-05 as a pilot alongside the older
`christ_connections` field; formalized as the sole schema field 2026-08-09
once `christ_connections` was retired — see the retirement note below): an
array of 1-3 short phrases on how this person points to Christ or reminds
us of the gospel — per the Theological Requirements' testament-aware
framing (OT figures point forward per Romans 4 / Hebrews 11, NT figures
relate to Christ's accomplished work directly). Full-tier only. Fewer than
3 entries is fine when that's all the text genuinely supports — do not pad
to hit the count.

**Eligibility:** only for *major* people, meaning at least one of: 3 or
more real Bible references (judged by actual narrative substance/verse
mentions, not literal `references`-array length — that array stores
citation *ranges*, e.g. `"Ruth 1-4"` is one entry covering four chapters,
so a literal array-length check structurally undercounts almost everyone
and should not be used on its own), has a Bible book named after them, or
is a known writer of a Bible book. Skip anyone who doesn't clear this bar,
even if they're otherwise full-tier.

**Voice (decided 2026-08-06, superseding an original direct-prayer-address
draft):** first-person-plural, "we/us/may we" — narrate the person's story
in third person, then turn it toward the reader ("may we trust like that
too," "Jesus leads us out of something even bigger"). Do **not** address
Jesus directly in second person ("Lord Jesus, You are...") — that reads too
much like putting words in the reader's mouth as an actual prayer. "We/us"
puts the speaker on equal footing with the reader rather than singling out
an individual "me." No age-segregating references (nothing that only makes
sense read aloud to a child) — the same phrase must work for an adult and
an 8-year-old in the same sitting. Every phrase must name "Jesus" (or
"God" where the phrase is really about the Father's action) somewhere in
that same phrase, since phrases may be shown independently and can't rely
on an earlier phrase in the array for context. Target ~20 words per
phrase, 28 words max. Still text-grounded: each phrase should trace to a
specific, real detail from the person's `adult_story` (an event, a line, a
choice), never generic praise that could apply to anyone. Renders on
person-detail pages as a "Thought for Today" section; the static
pre-renderer always uses the array's first phrase for determinism, while
client-side code may rotate entries for visitors. Example (Noah):
- "Noah walked with God while the whole world turned away. May we stay faithful too, even when no one else around us is."
- "God judged the world but saved Noah's family through the ark. Jesus is our ark, the one safe place from judgment."
- "Even Noah, saved from the flood, still stumbled into sin afterward. We don't need to be saved again — we simply need God's grace again, every day."

**Reading-level calibration (added 2026-09-06).** A first simplification
pass on a sample of entries overshot — the phrases were simpler but read
as patronizing. Aim for a capable 10-year-old, not the youngest possible
reader. Concretely:
- **Keep the precise word when it is the right word** and the sentence
  carries enough context for it. "Skeptical," "mercy," "prophet,"
  "governor," "sacrifice," "talisman," "promise" are all fine when the
  sentence explains itself. Do not trade an exact word for a vague
  caricature — "clever people who loved to argue" for philosophers or
  skeptics, "a mean man" for an opponent — that loses accuracy and is
  itself what sounds condescending.
- **No narrator feeling-labels.** Don't tell the reader how to react to
  the facts — cut "It is a sad story," "It was a frightening day," "This
  is hard to read." State what happened plainly; the reflection belongs
  in the "we/us" turn, not an aside about the mood.
- **One clarifying touch is enough.** A single plain-language gloss for a
  hard idea helps; stacking two or three ("came home with prisoners,
  ready to make them slaves, which was cruel and wrong") talks down.
  Trust the reader to feel the weight.
- **Read-aloud test:** the phrase must not sound condescending read to an
  adult. If a clause exists only to spell out what an adult would find
  obvious, cut it.
- Age simplification only shortens sentences and removes genuinely
  unfamiliar vocabulary. It never softens, blurs, or adds editorial
  commentary to what the text actually says — the same principle already
  governing the quiz Easy-difficulty rules.

**Quality pass, completed (2026-09-04).** Andrew flagged that many
`devotionals` entries, while technically following the voice/length rules
above, read as formulaic — generated from a two-sentence template
("{Name}'s story teaches us about {topic}; may we look to Jesus, whose
grace and truth never fail." / "Through {Name}'s experience of {topic},
God teaches us to trust His wisdom and follow Jesus faithfully.") filled
in with a topic word rather than a genuine connection to the story. The
template covered 221 of the ~654 devotionals-carrying people (found via
`grep -l "story teaches us about" data/people/*.json`), including major
figures like David and Stephen, not just minor ones. Andrew authorized
**doubling the length cap to ~56 words/phrase** (from the ~28 above) to
allow room for a real connection, and asked for less formulaic phrasing
generally. Done in two passes: a 12-person pilot (`baasha`, `david`,
`stephen`, `isaac`, `caleb`, `jonah`, `miriam`, `josiah`, `nicodemus`,
`phinehas`, `enoch`, `sarah`) written by hand, then — after Andrew
approved the pilot — the remaining 209 people rewritten via 7 parallel
subagents (~30 people each), each given the same rules, banned-phrase
list, and worked examples as the pilot. Every phrase across all 221
people traces to a specific `adult_story` beat (e.g. David's phrase names
Nathan's confrontation and Psalm 51, not just "repentance") rather than
restating a topic label; morally negative/tragic figures generally use a
warning-or-contrast framing rather than a forced positive typology.
Verified programmatically afterward: all 221 files valid JSON, no
leftover template strings, every phrase names "Jesus" or "God" within
itself, all ≤56 words (8 that initially ran over were trimmed by hand).
Re-ran `_build/generate_static_site.py` after, so `people/*.html` reflects
all 221 changes. If a similar formulaic pattern is ever found again in
the remaining ~433 devotionals-carrying people, the same
template/banned-phrase/worked-example approach is reusable — but nothing
currently known needs it; this pass only targeted the specific template
described above. (In passing, batch work surfaced that `jehoiada` and
`jehoiada-2` were conflated the same way as the Name Disambiguation
section's `sheba`/`mordecai`/etc. entries — see that section for the fix,
made 2026-09-04.)

**`christ_connections` retired 2026-08-09.** An earlier field with the same
Christ-pointing purpose but a different voice (first-person direct prayer,
e.g. "Lord Jesus, You are David's greater Son") and up to 3 phrases per
person. It was piloted alongside `devotionals` starting 2026-08-05, never
actually rendered anywhere on the site, and was fully removed from all 420
person entries that had it on 2026-08-09 in favor of `devotionals`
covering this role going forward. May be reintroduced later for a
*different* purpose — if so, treat that as a new field, not a revival of
this one's old voice/rules.

**`christ_connections` reintroduced 2026-08-10, as a genuinely new field
that happens to reuse the old name — not a revival of the retired
first-person-prayer field above.** New shape: an array of
`{"type": ..., "reference": ...}` objects, e.g.
`{"type": "ancestor", "reference": "Matthew 1:6"}`. Unlike `devotionals`
(a homiletical reflection, freely composed), this field is a factual
index: it records only connections the biblical text **itself** explicitly
states, each anchored to the specific reference that states it — never a
connection later Christian tradition draws (e.g. common devotional
typology for Joseph son of Jacob is deliberately excluded — no NT text
explicitly calls him a type of Christ, unlike Adam in Romans 5:14 or
Melchizedek in Hebrews 7). Categories in use so far: `ancestor` (named in
Jesus' genealogy, Matthew 1 or Luke 3), `family` (Jesus' actual mother,
legal father, or named siblings), `apostle`/`disciple` (explicitly called
one of the Twelve, or explicitly described as a follower of Jesus),
`forerunner` (John the Baptist), `type` (an NT text explicitly draws a
figurative/typological comparison to Christ), `prophecy` (an OT prophecy
the NT explicitly quotes or applies to Jesus), and `witness` (someone the
text shows explicitly recognizing or testifying about Christ, e.g. Simeon,
Anna, or a resurrection appearance). A person can have zero, one, or
several entries; most full-tier people will have **none**, and that's
expected, not a gap — this field intentionally does not attempt one
connection per person the way `devotionals` eventually did. The
2026-08-10 pass populated 72 of 699 full-tier entries (the Matthew
1/Luke 3 genealogy line so far as it overlaps full-tier people, the
Twelve plus Matthias/Barnabas/Paul, a handful of explicit OT
types/prophecies, and a few explicit eyewitness-testimony cases) as a
first, deliberately non-exhaustive pass — extending it to more figures
with a genuinely explicit textual connection is a reasonable follow-up,
but do not pad entries to "cover everyone." **Data-collection only: not
yet surfaced in the UI** (no rendering code reads this field) —
storage-only, same holding pattern the old field spent its whole life in
before retirement, so revisit whether/how to render it before assuming
it's inert forever.

**Promotion rule** (decided 2026-08-03): a person belongs in the full tier
whenever Scripture narrates something about them beyond a bare name/parentage
listing — an action, words, or a distinguishing episode — even a minor one
(e.g. Ahimaaz the runner, Nicolas one of the seven in Acts 6). A name that
occurs only inside genealogy-list passages (Genesis 5/10/11/36, 1 Chronicles
1-9, Ezra 2, Nehemiah 7/12, and similar) with nothing else said about them
stays a stub — there is no narrative content to write, and inventing any
would violate the Factual Accuracy rules above. When in doubt, check what
the actual verse(s) say before deciding, not just whether the reference
falls outside a known genealogy chapter — many single-verse mentions outside
those chapters (e.g. a name in a wall-builders list or an officials roster)
are still just a name with no narrative, and should stay stubs.

### Minimal (stub) entries
For people with no narrative in Scripture — a name appearing in a genealogy
or list with nothing else said about them. Gets: `person_id`, `alt_names`,
book/chapter/verse references, genealogy relationship edges (parent/child,
tribe, etc.), and nothing else. No image, no story, no human-review badge
(nothing was generated that needs reviewing). These exist primarily so the
connections/genealogy graph can be
complete.

`tier: "full" | "stub"` on every entry marks which one applies.

Note: "Memorials" (physical gravesites, museums) mostly doesn't apply to
biblical figures — drop that field for this project except in rare cases with
a real, documented, traditional site (e.g. the traditional Tomb of the
Patriarchs) that's worth noting as *tradition*, not confirmed fact.

---

## Bible Version Handling

- **NASB is the default/base translation** for canonical name spelling and
  the id/lookup system.
- The site lets visitors select between **NASB and KJV** for name-display
  purposes (decided 2026-07-30) — this changes displayed **name spelling
  only**, defaulting to NASB. NIV/ESV may be added later without a schema
  change (`alt_names` already generalizes to any number of translations) but
  are not in scope for the initial build.
- **No verse text is stored or quoted anywhere on the site**, in any
  translation, for copyright reasons. NASB/ESV/NIV are all copyrighted with
  quotation-limit policies that don't scale to thousands of entries. Use
  chapter:verse **references** only (e.g. "Genesis 12:1–3"), which are
  version-stable and need no licensing. KJV and the NET Bible are both
  permissively licensed for quotation and may be revisited later as an
  exception if a compelling feature needs it — not in scope now.
- Every person gets one unique `person_id` plus an `alt_names` array holding
  alternate spellings across translations. This matters most for KJV, which
  splits OT/NT spelling for the same person transliterated differently in
  each testament (Elijah/Elias, Isaiah/Esaias, Hosea/Osee, Noah/Noe,
  Boaz/Booz) — without `alt_names`, search and the connections graph would
  treat these as two different people.

---

## JSON Schema — Person Entry (draft)

```json
{
  "person_id": "elijah",
  "name": "Elijah",
  "alt_names": ["Elias"],
  "tier": "full",
  "testament": "OT",
  "gender": "male",
  "era": "Divided Monarchy",
  "geographic_setting": ["Gilead", "Kingdom of Israel"],
  "references": ["1 Kings 17-19", "1 Kings 21", "2 Kings 1-2", "Malachi 4:5-6"],
  "first_reference": "1 Kings 17-19",
  "topics": ["prophecy", "faith under persecution", "God's provision"],
  "interpretive_dispute": false,
  "interpretive_note": "",
  "source_summary": "Brief factual summary grounded in the biblical text",
  "family_friendly_summary": "Up to 150 words, 8-and-up reading level.",
  "adult_story": "Up to 250 words. Family/relationship context is folded in here, not a separate field.",
  "devotionals": [
    "1-3 short we/us-voice phrases (~20 words, 28 max) on how this person points to Christ or the gospel.",
    "Old Testament figures point forward per Romans 4 / Hebrews 11 framing; New Testament figures relate to Christ's accomplished work directly.",
    "Full-tier, eligible ('major') entries only. Fewer than 3 is fine if that's all the text supports — do not pad."
  ],
  "name_meaning": {
    "meaning": "The LORD is my God",
    "language": "Hebrew"
  },
  "image": {
    "file": "elijah.jpg",
    "prompt_used": "Simple outline/line-art illustration, ancient Near Eastern prophet, minimal detail, low file size...",
    "prompt_image_source": null,
    "caption": "AI-generated image — no copyright claimed"
  },
  "genealogy": {
    "father": null,
    "mother": null,
    "spouses": [],
    "children": []
  },
  "review": {
    "human_reviewed": false,
    "reviewed_by": "",
    "reviewed_date": ""
  }
}
```

Stub entry (minimal tier):

```json
{
  "person_id": "jahdai",
  "name": "Jahdai",
  "alt_names": [],
  "tier": "stub",
  "testament": "OT",
  "gender": "male",
  "references": ["1 Chronicles 2:47"],
  "first_reference": "1 Chronicles 2:47",
  "genealogy": {
    "father": "caleb-son-of-hezron",
    "mother": null,
    "spouses": [],
    "children": []
  }
}
```

**`first_reference`** (decided 2026-08-01): every person, full or stub, carries
this field — the single reference where they are first named in Scripture,
always equal to `references[0]`. The `references` arrays throughout the
dataset are already in canonical book order (confirmed by sampling the
BradyStephenson import), so this is a derived convenience field, not
independently curated — regenerate it from `references[0]` if the
references array for a person is ever edited.

**`gender`** (added 2026-08-01): `"male" | "female"`, present on every person
(full or stub). Backfilled from the BradyStephenson dataset's `sex` column
(`_build/backfill_gender.py`, `data/people/*.json` + `data/people.json`) —
not independently curated, and not stored for the 4 dataset rows that are
titles rather than named individuals (e.g. "the angel of the LORD"), which
the site's import intentionally never turned into person entries in the
first place. Used to render a `(M)`/`(F)` marker after a person's name on
person pages' Connections section, the People search page, and the
connections graph's sidebar card, and to color-code names on the
connections graph (dark blue for male, dark red for female).

**`name_meaning`** (added 2026-08-10, full-tier only): `{"meaning": ..., "language": ...}`,
the etymological meaning of the person's own `name` and the language it
comes from. Rendered on the person-detail page header, under the name (and
under `alt_names` when present) — see `render_full_person_body()` in
`_build/generate_static_site.py`. Sourced primarily from **Hitchcock's Bible
Names Dictionary** (Roswell D. Hitchcock, 1869, public domain — added to the
Reliable Sources list below), fetched programmatically for all 589 unique
full-tier names; the ~80 names Hitchcock's page happened to omit (including
surprisingly common ones like Michael and Matthew) and all ~55 multi-word or
hyphenated compound names (e.g. "Mary Magdalene," "Ben-hadad") were
hand-researched and cross-checked instead, since Hitchcock's entries for
those either didn't exist or only captured one half of the name. `language`
defaults to Hebrew for OT-tier people and Greek for NT-tier people (the
language the *text* is written in), but is overridden per-name for anyone
whose name is actually of different origin — Latin (Paul, Mark, Silas'
household, most Roman officials), Aramaic (Barnabas, Thomas, Martha, Bar-
prefixed names), or a foreign king/court name (Persian: Cyrus, Esther,
Ahasuerus; Akkadian/Babylonian/Assyrian: Nebuchadnezzar, Sennacherib,
Tiglath-pileser; Egyptian: Pharaoh, Potiphar; and smaller one-off cases like
Goliath's Philistine origin or Candace, which is actually a Meroitic/Cushite
royal *title*, not a personal name at all). A meaning of "uncertain" is used
where scholarship itself doesn't agree (e.g. Methuselah, several minor
Persian court officials) rather than picking one silently, per the Factual
Accuracy rules above. Stub entries never get this field, matching every
other curated full-tier-only field (see Coverage and Two-Tier Depth).
`_build/backfill_name_meaning.py` holds the full name→meaning/language
mapping and is safe to re-run (same "exists on disk, documented here, not
committed since `_build/` is gitignored by default" pattern already used by
`_build/backfill_lifespan_years.py` — see the Timeline section) — if new
full-tier people are promoted later, add their name to that script's dict
the same way (Hitchcock's first, hand-research for gaps/compounds) before
re-running it.

**Per-definition sources (added 2026-09-27).** `name_meaning` may carry a
`sources` array, rendered under the meaning on the person page as
"Explained in {reference} · Source: Hitchcock's Bible Names Dictionary"
(link):
- `{"type": "scripture", "reference": "Genesis 17:5"}` — only where the
  text itself explains the name (a "because…" naming clause, "which
  translated means…", Ruth 1:20). Keyed by **person_id**, not name, in the
  script's `SCRIPTURE_EXPLAINED` dict, since Genesis 30:24 explains the
  patriarch Joseph's name, not every Joseph's. Implicit puns (Onesimus in
  Philemon 11, Jezreel in Hosea 2:22) are deliberately excluded. 39 people.
- `{"type": "hitchcock", "url": ...}` — only where Hitchcock's entry
  actually supports our meaning text (verified against the complete CCEL
  text, not just the existence of an entry). The URL is bible-history.com's
  per-name page when its copy is complete. Otherwise it is CCEL's full-text page
  (`ccel.org/ccel/hitchcock/bible_names/bible_names.html`) with a
  `#:~:text=` fragment on the entry's line, because bible-history.com's copy
  truncates entries at the first comma and reduces "X, or Y, gloss"
  entries to bare "or Y". The mapping lives in
  `_build/name_meaning_hitchcock_urls.json` (514 names, covering 614 people).
- No `sources` → Hitchcock has no entry, or our meaning deliberately departs
  from his (modern etymology, e.g. Michael, Esther, the Akkadian royal
  names). 81 people.

The same audit found that the original scrape had inherited
bible-history.com's comma truncation. Twelve meanings had lost their
"of the Lord/of God" clause, so Jehoiakim read "Avenging" instead of
"Avenging, or establishing, or resurrection, of the Lord". Those twelve were
restored to Hitchcock's full text. Barnabas (Acts 4:36, "son of
encouragement") and Esau (Genesis 25:25, "hairy") were changed to lead with
the meaning Scripture itself gives.

**`disambiguation`** (added 2026-08-03, index-only): a derived string field
on `data/people.json` entries for anyone who shares their `name` with
another person — see the "Name Disambiguation" section below for the rules
and regeneration script. Not part of the per-person JSON schema shown
above; computed and stored only in the lightweight index.

`era` taxonomy is finalized (see Open Questions history below). Still open:
whether `geographic_setting` is worth a controlled vocabulary for filtering
the way Lives of Faith uses `region` — revisit once enough full entries exist
to see the actual spread of locations.

Note on `interpretive_dispute`/`interpretive_note` (decided 2026-07-30): this
is a deliberately distinct field from Lives of Faith's `flagged`/`footnote`,
not a renamed reuse. Lives of Faith's field flags *moral/historical concerns*
about a person. That concept has no equivalent here — per the Theological
Requirements above, Scripture's own honesty about a hero's sin (David,
Solomon, Noah, Abraham, Peter, Jonah) is the text itself, never a
footnote-worthy concern, and must never be marked via this field.
`interpretive_dispute`/`interpretive_note` exists only for *interpretive*
questions: disputed authorship, disputed identification (e.g. "the beloved
disciple"), disputed chronology, or a figure whose portrayal differs sharply
across Christian traditions.

---

## Images

- **No claim of historical accuracy is possible** — there is no photographic
  or contemporary-portrait record for any biblical figure, unlike Lives of
  Faith's post-Renaissance subjects. Because of this:
  - Style is **simple outline/line-art, low detail, low file size** — not
    photorealistic. This is honest about what these images are (illustrative,
    not evidentiary) and solves the payload-size problem at 3,000 entries.
  - A "public domain reference image" requirement (mandatory on Lives of
    Faith) doesn't apply the same way. A reference may optionally be drawn
    from public-domain classical/traditional religious art for loose
    compositional guidance, but must be labeled in `prompt_image_source` as
    "artistic tradition, not historical record" rather than implying
    likeness accuracy.
- Same caption-burning requirement as Lives of Faith: every published image
  gets a caption identifying its origin burned into the file itself, not
  just an HTML caption. If an image is AI-generated, that caption reads
  "AI-generated image — no copyright claimed"; see the note below for the
  case where it isn't.
- Only full-tier entries with a story get an image. Stub entries never do.

**Note on the seed-set illustrations (2026-07-30):** the six seed images
(Abraham, Moses, David, Ruth, Peter, Paul) were *not* AI-generated — no
AI image-generation tool was available in the environment they were built
in. They're hand-authored SVG line art instead: a plain robed silhouette
with no attempted face, distinguished only by one symbolic prop per person
(Abraham gesturing at stars, Moses with staff and tablets, David with crown
and sling, Ruth with a wheat sheaf, Peter with a key, Paul with a scroll and
radiating light). This still satisfies the style requirement above (simple,
low-detail, no likeness claim) but is a symbolic-emblem approach rather than
a figurative illustration of the person, and their captions say so
("Original line-art illustration...") rather than claiming AI generation,
which would be false. Caption text is *not* burned into these six PNGs
(unlike the AI-generated-image requirement above) since there's no
provenance ambiguity to guard against for original hand-authored vector
art. Revisit this approach once a real image-generation pipeline is
available for the site — decide then whether to keep the symbolic-emblem
style at scale or switch to AI-generated figurative portraits per the
original spec. (The seed set has since grown past the original six as more
full-tier entries were hand-illustrated with their own unique prop, e.g.
Aaron, Sarah, Solomon, Bathsheba, Jochebed — see `images/portraits/*.svg`
for the current roster of person-specific icons.)

**Generic role icons (decided 2026-07-31, extended 2026-08-01):** every
full-tier ("major") person — anyone with enough narrative to get a story,
not just a name in a list, including figures like Mephibosheth, Onesimus, or
Goliath — must have an icon. Hand-authoring a unique symbolic prop per
person doesn't scale, so seven shared generic icons exist and are reused
across many people rather than duplicated per person:
- **King** — a robed, crowned man with a sceptre.
- **Queen** — a veiled, crowned woman (for female monarchs, e.g. Jezebel,
  Athaliah, Queen of Sheba).
- **Prophet** — a robed figure with a hand raised in proclamation.
- **Priest** — a robed figure in priestly vestments.
- **Warrior** — an armed figure with helmet, sword, and shield.
- **Figure** — a plain robed figure with no prop, for full-tier *male*
  people who don't fit any of the roles above (e.g. Mephibosheth, Onesimus).
- **Woman** — a plain veiled woman, for full-tier *female* people who
  aren't a monarch and don't have a unique icon (e.g. Rachel, Hannah,
  Priscilla).

**Art style (updated 2026-09-01):** the generic icons were originally
hand-drawn outline/line-art SVGs. They were replaced 2026-09-01 with
AI-generated stained-glass-style illustrations matching the per-person
`images/portraits2-web/` portraits. Unlike the named portraits, these shared
fallbacks have no nameplate, role label, caption, or other text burned into
the artwork. Layout on disk:
- `images/portraits/generic-<role>.jpg` — the served file (512px, ~95KB),
  what every `image.file` / index `image` value points at. Resolved
  straight from `images/portraits/` by `resolve_portrait_file()` (no
  `portraits2-web` entry, since these are shared, not per-person).
- `images/portraits2/generic-<role>.png` — the 1024px lossless source,
  kept for regeneration. `_build/gen_generics.py` resizes it to the served
  JPEG (gitignored/on-disk like the other `_build` helpers, safe to re-run).
- `images/portraits/generic-<role>.svg` — the retired original line art,
  left on disk for history; nothing references it.

Rule going forward: **keep a person's existing unique hand-drawn icon if one
already exists** (check `images/portraits/[person_id].svg`); only assign a
generic role icon to full-tier people who don't have one. Pick Figure vs.
Woman (and King vs. Queen for monarchs) by the person's `gender` field. Set
`image.file` to the shared filename (e.g. `"generic-priest.jpg"`), and
`image.caption` to `"Generic stained-glass icon for {role}s — symbolic, no
claim of likeness"`. The lightweight index (`data/people.json`) also carries a
flat `image` filename string per full-tier entry (not the full nested
object) so client-side code (`js/app.js`'s `portraitImg()`) can render an
avatar without fetching the per-person JSON file — keep that field in sync
whenever a full-tier person's `image.file` changes.

---

## Tribal Affiliation (added 2026-08-10)

A `tribe` field records which of the twelve tribes of Israel a full-tier
person belongs to, where the text states or clearly implies it. Shape:

```json
"tribe": {
  "name": "Levi",
  "reference": "Exodus 6:20"
}
```

Stored on the full-tier person file (`data/people/<id>.json`) and mirrored
as a flat `tribe` name string on the `data/people.json` index entry (same
"index carries a flat convenience copy" pattern already used for `image`).
Computed by `_build/backfill_tribe.py` (gitignored like the site's other
one-time backfill scripts — see `name_meaning`'s note above — safe to
re-run; add new person_ids to its `EXPLICIT`/`CHAIN_REFERENCE` dicts and
re-run rather than hand-editing the JSON output). **Rendered** on the
timeline's tribe filter, the `charts/twelve-tribes.html` chart, and
(since 2026-10-10) the person-page header as "Tribe of {name}
({reference})", with the name linked to the twelve-tribes chart
(`tribe_line()` in `_build/generate_static_site.py`).

**Deliberately incomplete — 204 of 699 full-tier people (mostly OT).**
Tribal membership only applies to physical descendants of Jacob/Israel;
most full-tier people are outside that entirely (pre-Jacob patriarchs,
Gentiles, foreign kings/officials, Canaanites/Moabites who married in
without themselves being reckoned to a tribe, and virtually every NT
figure whose tribe Scripture never states). Even among Israelites, the
bar for inclusion is deliberately narrow — do not lower it without
revisiting this section:

1. **Explicit statement** — Scripture directly names the tribe or uses a
   tribal epithet attached to the person themselves ("of the tribe of
   Judah," "Ehud... the Benjamite," "Jeroboam... an Ephraimite," "a
   Levite," "Jair the son of Manasseh"). Highest confidence; the
   `reference` cited is the verse making the statement.
2. **Genealogy-chain inference** — the person's own `genealogy.father`
   chain (walked up through `data/people.json`, which the Timeline section
   above already established carries genealogy for both tiers) reaches one
   of the twelve tribal-head person_ids (`reuben`, `simeon`, `levi`,
   `judah`, `dan`, `naphtali`, `gad`, `asher`, `issachar`, `zebulun`,
   `ephraim`, `manasseh`, `benjamin`). Covers the Davidic/Judah royal line,
   the Aaronic/Levitical priestly and musician lines, and a handful of
   other documented Chronicles genealogies. The `reference` cited is the
   Scripture genealogy passage (1 Chronicles 2–9, Ruth 4, Ezra 7, Numbers
   26–27, etc.), not a literal verse-by-verse citation for every link.
3. **Explicit statement overrides the chain when they conflict.** Jair is
   the one case found so far: 1 Chronicles 2:21-22 traces him through
   Hezron (Judah) via his mother, a daughter of Machir of Manasseh, but
   Numbers 32:41 explicitly calls him "the son of Manasseh" — his own
   territorial reckoning in Gilead. The field uses Manasseh, per the
   explicit text, not the patrilineal chain.

**Deliberately excluded even when a tribe might be guessable:** a
person's *hometown* alone (e.g. Bethlehem, Shiloh, a "hill country of
Ephraim" residence) is not treated as sufficient basis unless the text
itself attaches the location to the person as a direct origin statement
("a man of Bethlehem in Judah," Ruth 1:1-2; "a man of the hill country of
Ephraim," Judges 17:1) rather than merely describing where they later
lived, sat in judgment, or held office (Deborah's judgment-seat location,
Elisha's Abel-meholah, Ahijah "the Shilonite," Ibzan's ambiguous
Bethlehem) — those were left out as not clearly enough stated, per the
Factual Accuracy section's "state disputed rather than picking a side"
rule. Territory shared by more than one tribe (Gilead — Gad, Reuben, and
half-Manasseh all held ground there) was also left out by default unless,
as with Jair, an explicit verse resolves it. Genuinely disputed
identifications (e.g. whether the genealogy in Zephaniah 1:1 names King
Hezekiah) were left out for the same reason.

**Data bugs found and fixed while building this (2026-08-10):**
- `data/people.json`'s index entry for **Dinah** had `genealogy.father:
  "jacob"` (the NT stub for Joseph-the-husband-of-Mary's father, Matthew
  1:16) instead of `"israel"` (the patriarch) — her own per-person file
  already had the correct value, so this was an index/file sync bug, not a
  source-data error. Fixed by copying the correct value into the index.
- **Gideon**'s `genealogy.father` was `"joash-3"` (King Joash of Judah,
  2 Kings 11 — son Ahaziah, reigned centuries after the judges) instead of
  `"joash"` (Joash the Abiezrite of Judges 6:11, whose own `children` field
  already correctly listed Gideon) — a person_id collision on a common
  name, the same category of bug as the `matthat`/`levi` and `sheba`/
  `sheba-4` issues already documented in the Name Disambiguation section.
  Fixed in both the index and `data/people/gideon.json`; this also
  corrected Gideon's page, which had been linking to the wrong Joash.
- **`jair-2`** (Judges 10:3-5, "Jair the Gileadite") has no `tribe` — it's a
  separate person_id from `jair` (the Numbers 32:41 / 1 Chronicles 2:21-22
  conquest-era figure some scholars identify as the same person), and
  Gilead's own multi-tribe territory makes the judge's tribe unresolvable
  from the text alone under this section's rules. At the time this was
  written, `jair` had also been found to be a conflation (the judge's
  story pasted onto the wrong person_id) — **fixed 2026-08-11** by writing
  `jair` its own accurate content from Numbers 32:41/Deuteronomy 3:14/
  1 Kings 4:13 rather than merging the two, since the identity question is
  itself genuinely disputed; see `jair`'s `interpretive_dispute`/
  `interpretive_note`. `jair-2` staying tribe-less is expected, not a gap.
- **`mordecai`** (Ezra 2:2, a returnee leader listed alongside Zerubbabel)
  had been conflated with `mordecai-2` (Esther's Mordecai, Esther 2:5-22) —
  its `adult_story`/`family_friendly_summary` were actually Esther's
  Mordecai's content pasted onto the wrong person_id. **Fixed 2026-08-11**
  (see the duplicate-id cleanup note below): `mordecai` was restored to a
  bare stub matching what Ezra 2:2 actually says (a name in a returnee
  list, no narrative), and keeps no `tribe` — correct, since a bare stub
  has no curated fields per the Coverage section above.

---

## Genealogy / Connections Graph

- Every person (full or stub) participates in the connections/genealogy
  graph — this is the site's core differentiator from existing "Bible
  people" reference sites.
- At ~3,000 people, genealogy edges (parent/child, tribal descent, marriage)
  cannot be curated one-by-one from prose the way Lives of Faith's
  `connections.json` is today. **Source dataset (decided 2026-07-30):
  [BradyStephenson/bible-data](https://github.com/bradystephenson/bible-data)**
  — CC BY 4.0 (attribution required, commercial use permitted). Use its
  `BibleData-Person`, `BibleData-PersonLabel` (Hebrew/Greek originals +
  Strong's numbers), and `BibleData-PersonRelationship` tables to
  bulk-generate parent/child edges and seed `person_id`/`alt_names`, then
  hand-add the smaller set of *narrative* relationship types (mentorship,
  conversion, rivalry, collaboration — same typed-edge model as Lives of
  Faith) only for full-tier entries where the story text documents them.
  Attribution to Brady Stephenson is required somewhere on the site (About
  page / footer) per CC BY 4.0 terms.
- Before bulk-importing, verify the current shape of the CSV/table exports
  (column names, ID scheme) directly from the repo, since this decision was
  made from repo documentation, not a hands-on data review.

### Connections Graph Page

Same pattern as Lives of Faith's `connections.html` — a radial graph
visualization with a combobox picker to select a starting person, network-size
counts, and greyed-out nodes for anyone unconnected to the current selection.
At biblical scale this page matters *more* than it does on Lives of Faith,
since most of a typical person's connections will be genealogical rather than
narrative (mentorship/conversion/etc.), so the graph is likely to be dominated
by long tribal-descent chains (e.g. the Genesis 5 and Genesis 11 "begat"
chains, the 1 Chronicles 1–9 genealogies). Depth/zoom defaults that work for
Lives of Faith's smaller, mostly-narrative-edge graph may not work unchanged
here — expect this to need its own tuning pass once real genealogy data from
BradyStephenson/bible-data is loaded, rather than assuming the original's
settings transfer directly.

---

## Name Disambiguation (decided 2026-08-03)

Distinct from the "Other people named X" grid already implemented at the
bottom of every Person Detail page, full or stub (`disambiguation_section()`
in `_build/generate_static_site.py`, icon + blurb + link — **extended
2026-08-11 to cover any tier pairing** (full-full, full-stub, stub-stub),
not just full-tier-to-full-tier as originally built; a stub's card has no
portrait/`source_summary` to draw on, so it shows a "name only" badge and a
reference-based blurb instead, built by `build_people_by_name()` reading
every person's own file rather than only full-tier ones). This section
covers a second, separate mechanism: a short inline qualifier shown next to
a person's *name* wherever it appears, for **any** person (full or stub)
who shares their `name` with another entry in the dataset — not just
full-tier collisions.

**Rules**, applied to whichever have data (never fabricated — see Factual
Accuracy above):
1. Full name / nickname / title, where the dataset already encodes one
   (an `alt_names` entry that extends the base name, e.g. base "Judas" +
   alt_name "Judas Iscariot" → "Iscariot"). Hand-curated for a small set of
   famous collisions so far — see the Known gap note below for the current
   roster and what's deliberately still left out.
2. Relationship to a named person: father, else mother, else first spouse,
   else first child, from the person's own `genealogy` edges — worded
   "son of"/"daughter of"/"husband of"/"wife of"/"father of"/"mother of" by
   the subject's `gender` (falls back to "child of"/"spouse of"/"parent
   of" when gender is unknown). The referent does not need to be a
   full-tier person — Scripture itself commonly disambiguates this way
   (e.g. "son of Zebedee" vs. "son of Alphaeus") even when the parent
   named is only a stub entry.
3. Abbreviated first reference: `first_reference` with its book name
   swapped for a standard abbreviation (e.g. "1 Chronicles 3:21" → "1 Chr
   3:21").

Parts that exist are joined (title/nickname, then relationship, then the
abbreviated reference in parentheses); a bare `"(Gen 4:1)"` is a valid
result when rules 1–2 have no data for that person. **Safety rule:** if two
or more people in the same name collision would get an *identical*
relationship phrase, the phrase doesn't disambiguate them and is suppressed
for those people (falls back to reference-only) rather than shown — this
generally signals a pre-existing data problem in the underlying genealogy
import rather than a real "we just don't know more" case.

**Regeneration:** `_build/generate_disambiguation.py` computes this from
`data/people/*.json` (genealogy, `first_reference`, `alt_names`) and bakes
the result into a `disambiguation` string field on `data/people.json`
index entries (same "index carries derived aid fields" pattern as
`_build/infer_stub_eras.py`) — not stored on the per-person files. Re-run
it (before `generate_static_site.py`) whenever genealogy, name,
`alt_names`, or `first_reference` values change.

**Rendered so far — People List page only** (`js/app.js`'s `personCard()`
and `_build/generate_static_site.py`'s `person_card_html()`, for both the
client-rendered and static-fallback grid): every full-tier ("not name
only") person's name renders in `<strong>`; stub-tier names render in
plain `<span>` — this bolding applies to *every* full-tier card, not only
those with a collision. Any person with a `disambiguation` value gets it
shown as a muted line under the name, whichever tier they are. **Person
Detail pages intentionally do not use this yet** — deferred per Andrew
2026-08-03 pending other fixes; when picked up, reuse the same
`disambiguation` index field rather than recomputing it, and decide
placement (byline under the name vs. inline).

**Known gap, partially addressed 2026-08-11:** rule 1 (title/nickname)
originally fired for only 1 of 1692 affected people (`alt_names` rarely
carried a fuller epithet). Hand-curated two more famous cases by adding an
extending `alt_names` entry, both textually explicit (never invented, per
Factual Accuracy): `john` (John the Baptist) got `"John the Baptist"`, and
`james`/`john-2` (the sons of Zebedee) each got `"{Name} Boanerges"`, since
Mark 3:17 states Jesus gave *both* brothers that surname jointly (rendered
per-person as "Boanerges" rather than its English gloss "Sons of Thunder,"
which only reads naturally as a joint phrase). Three other famous
epithets from the original list of examples — Mary **Magdalene**, Simon
the **Zealot**, and Simon **Iscariot** (John 6:71's Judas's father) — turn
out to already carry their epithet, but baked directly into the person's
canonical `name` field (e.g. `name: "Mary Magdalene"`) rather than as an
`alt_names` extension of a bare "Mary"/"Simon". That's a stronger form of
disambiguation in every context the name renders (not just the People List
page), but as a side effect these three don't match any collision group by
exact `name`, so they currently get **no** `disambiguation` value at all —
not even the reference-only fallback every other collision gets. Left as
is rather than renamed to "fix" this, since renaming their canonical
`name` field to reuse the alt_names mechanism would change their displayed
name site-wide (person page header, connections graph, quiz text, meta
tags) well beyond the scope of a disambiguation-string fix. The remaining
~480 collision groups still have no comparable textual epithet and
shouldn't get one invented for them.

**Data-quality issue discovered while building this (2026-08-03), fixed
2026-08-05 through 2026-08-11:** several name collisions had resolved to
identical relationship phrases *and* overlapping/identical
`first_reference` values, which turned out to be genuine duplicate/
conflated person entries from the BradyStephenson import rather than two
different biblical individuals. All now resolved: `enoch`/`enoch-2` (both
originally cited Genesis 5:18-24) were split 2026-08-05, with the Cain-line
Enoch renamed `enoch-son-of-cain`; `zerubbabel`/`zerubbabel-2`/
`zerubbabel-3` (son of Shealtiel) were merged 2026-08-05 into a single
`zerubbabel`; and `matthat`/`matthat-2` (Luke 3:24 and 3:29 — Luke's
genealogy genuinely contains two men named Matthat) now correctly
descend from two distinct Levis, `levi-2` and `levi-3`, rather than both
pointing at the one collapsed `levi` person_id. The disambiguation
script's safety rule (above) is unaffected by any of this — it still
exists to catch the *next* case of this bug pattern, not just these ones.

**Another instance found 2026-08-06, fixed 2026-08-11:** `sheba` and
`sheba-4` had been two full-tier entries for the same 2 Samuel 20 rebel
against David (the `adult_story`/`family_friendly_summary` text was
essentially the same episode) — but `sheba`'s `references`/
`first_reference` were wrongly set to `Genesis 10:7`/`1 Chronicles 1:9`,
which actually belong to a different, unrelated Table-of-Nations Sheba
(son of Raamah). This wasn't just a cosmetic disambiguation glitch: it fed
a real bug in `_build/infer_stub_eras.py` (see the Timeline section) that
silently mis-era'd `sheba` as "Primeval History" internally and
BFS-propagated that to his stub son Bichri; that script bug was fixed
2026-08-06 to no longer trust a guessed book default over a full-tier
person's own curated `era`. The underlying duplicate itself — along with,
in the same 2026-08-11 pass, the `mordecai`/`mordecai-2`, `elon`/`elon-3`,
and `menachem`/`menahem` conflations, and the `jair`/`jair-2` identity
question discussed under Tribal Affiliation above — was fixed then: `sheba` was
demoted to a bare stub matching its real Genesis 10:7 Table-of-Nations
identity (no narrative to tell), its wrong `genealogy.father` corrected
from `bichri` to `raamah`, and `sheba-4` kept the 2 Samuel 20 rebel's
story. Each fix also repointed any `quiz.json` question or
`connections.json` edge that had been mistagged to the wrong half of its
pair.

**Another instance found and fixed 2026-09-04:** `jehoiada`'s own
`references`/`first_reference` (2 Samuel 8:18, 20:23, 23:20-22; 1 Kings
1:8-44, 2:25-46, 4:4; 1 Chronicles 11:22-24, 12:27, 18:17, 27:6-34) are
for the Jehoiada who joined David's forces at Hebron with 3,700 men (1
Chronicles 12:27) and fathered Benaiah, David's mighty man — a different,
earlier person from `jehoiada-2` (2 Kings 11; 2 Chronicles 22-24), the
high priest generations later who hid the infant Joash from Athaliah and
married Jehosheba. Despite that, `jehoiada`'s `adult_story`,
`family_friendly_summary`, `devotionals`, `tribe.reference`, and `era`
had all been filled in with `jehoiada-2`'s Joash-rescue content instead
(including `era: "Divided Monarchy"`, which is also simply wrong for a
contemporary of David — that reign predates the kingdom split), plus a
`genealogy.spouses` edge to `jehosheba` that `jehosheba`'s own file
didn't reciprocate (confirming it was spurious rather than a second
marriage). `connections.json` had the correct edges throughout
(`jehoiada`→`benaiah`, `jehoiada-2`→`zechariah-12`/`jehosheba`) and
needed no change — only the two person files, `jehoiada`'s
`data/people.json` index entry, and one `quiz.json` question (Jehoiada's
death at 130, buried among the kings, 2 Chronicles 24:15-16 — retagged
from `jehoiada` to `jehoiada-2`, since that fact is `jehoiada-2`'s) were
wrong. `jehoiada`'s per-person portrait images
(`images/portraits2/jehoiada.png`, `images/portraits2-web/jehoiada.jpg`)
were generated from the old, wrong content and likely still visually
depict the Joash story rather than this person's actual identity — not
regenerated as part of this fix, left as a flagged follow-up.

**`abishai`/Ishmaiah split 2026-10-07.** The BradyStephenson source
files 1 Chronicles 12:4's "Ishmaiah the Gibeonite" under `Abishai_1`.
That can't be right: 12:2-4 lists Saul's Benjaminite kinsmen, and Abishai
was Zeruiah's son, of Judah. `abishai` lost the "Ishmaiah" alt name and
that reference. The Gibeonite is now the stub `ishmaiah-2`, separate from
`ishmaiah` (1 Chronicles 27:19, son of Obadiah). Re-importing from the
source would bring the conflation back.

**Known era bug, not fixed (found 2026-10-07):** `infer_stub_eras.py`'s
`book_default_era` treats every chapter of 1 Chronicles from 9 on as
high-confidence Post-Exile. Only chapter 9 is post-exile; chapters 10-29
are Saul and David. That puts 243 stubs (David's mighty men, his Levites
and officials, `ishmaiah-2`) in the wrong era band. A one-line change to
United Monarchy was tried and reverted. The genealogy BFS then dragged
Nehemiah 12:35's returnees (whose chain runs back to Asaph) and others
centuries earlier, and treating Ezra/Nehemiah as high-confidence
post-exile anchors pulled Asaph's David-era sons forward instead. A fix
needs to stop BFS from crossing long genealogy chains, not just change
the book default.

**Six self-documented bundles split 2026-09-27.** Found by scanning
full-tier `interpretive_note` text for admissions like "bundles two men" /
"mixes two distinct". Each entry's story stayed on its existing person_id;
the other man's references and genealogy moved to a new or existing stub:
- `james` (son of Zebedee) had the Lord's brother's references (Acts
  12:17, 15:13-21, 21:18; 1 Corinthians 15:7; Galatians 1:19, 2:9-12). These
  moved to `james-3`, whose story now tells the Jerusalem-church part from
  them. Added a `james`↔`john-2` collaboration edge, because the
  in-prose linker could no longer choose between the two Jameses by shared
  chapter.
- `gemariah` is now only the son of Hilkiah (Jeremiah 29:3, envoy
  carrying Jeremiah's letter; no devotionals, `spotlight_eligible: false`).
  `gemariah-2` (son of Shaphan) was promoted to full with the Jeremiah 36
  scroll story, its portrait (renamed from `gemariah.*`), and the
  `elnathan`/`delaiah-5` edges.
- `obadiah-5` is now only Jehoshaphat's teaching official (2 Chronicles
  17:7; devotionals dropped because one reference is below the eligibility
  bar). The gatekeeper "Abda" (1 Chronicles 9:16; Nehemiah 11:17) is the new
  stub `obadiah-13`.
- `oded` is now only the Ahaz-era prophet (2 Chronicles 28:9-15). Azariah's
  father (2 Chronicles 15:1, 8) is the new stub `oded-2`.
- `azariah` is now only Uzziah's chief priest (2 Chronicles 26:17-20;
  explicit Levi tribe via `backfill_tribe.py`'s `EXPLICIT`). New stubs:
  `azariah-17` for Azariah son of Johanan (1 Chronicles 6:10-11; Ezra 7:3;
  father of `amariah-2`) and `azariah-18` for Azariah son of Zadok (1
  Kings 4:2). The possible identification of Uzziah's priest with
  `azariah-17` is covered in the interpretive note, not resolved.
- `pharaoh-7` was renamed "Pharaoh Hophra" (Jeremiah 44:30 names him; the
  other oracles are identified with him by date, as the note says).
  Jeremiah 25:19 and 47:1 moved to `pharaoh-neco`, which gained an
  `interpretive_note` explaining why they are assigned to Neco.

---

## Timeline

Same concept as Lives of Faith's `timeline.html` — a chronological view across
all full-tier people — but biblical chronology is a fundamentally harder
problem than post-Reformation history, and this needs to be designed for from
the start rather than discovered as a bug later:

**Extended 2026-08-01 to include everyone in the genealogical ("x begat y")
chains, not just full-tier entries** — Genesis 5, Genesis 11, 1 Chronicles
1-9, and similar passages are the site's core differentiator and belong on
the timeline even though almost none of those names have a narrative.
Consequences for the data model:
- Stub entries now also carry an inferred `era` (and where derivable,
  `region` and a minimal `genealogy` of father/mother/spouses) in the
  lightweight index (`data/people.json`), computed by
  `_build/infer_stub_eras.py`: walk the genealogy graph out from every
  full-tier person's known `era`, propagating to unresolved
  parents/children/spouses until no more can be resolved, then fall back to
  a default `era` by the book their `first_reference` falls in for anyone
  never connected to a known-era anchor. This is a derived visualization
  aid, not curated content — it does not make a stub eligible for a
  human-review badge or any other full-tier treatment.
- The timeline page (`js/app.js`) now builds its dataset directly from the
  index rather than fetching every person's full JSON file, since the index
  now carries every field the timeline needs (`era`, `region`, `genealogy`,
  `timeline`, `first_reference`, `name`) for both tiers. Re-run
  `_build/infer_stub_eras.py` (before `generate_static_site.py`) whenever
  genealogy data or full-tier `era`/`timeline` values change.

**Bug found and fixed 2026-08-05:** the index never actually carried
`first_reference` despite the paragraph above saying it does — every
era-precision person's narrative (book/chapter) rank came back `null`, so
left-to-right order within an era band fell back to a broken
`Infinity - Infinity` (`NaN`) sort comparator instead of Scripture's own
order. Visibly, this put Enoch and (Noah's father) Lamech ahead of Cain and
Abel in Primeval History. Separately, 917 index entries were missing
`genealogy` their own person file had (also blocked the parent-anchoring
pass — e.g. Cain's-line Lamech had no `father: methushael` in the index even
though his person file did). Fixed via two new one-time backfill scripts,
`_build/backfill_first_reference.py` and `_build/backfill_genealogy.py`
(both safe to re-run), plus updating `_build/import_bible_data.py` and
`_build/sync_promoted_tiers.py` so newly-created/promoted index entries
keep carrying both fields going forward.

**New rule added the same day:** an era-precision person with no
`first_reference` of their own *and* no ranked parent/spouse to inherit a
position from after the relaxation passes has no textual or genealogical
basis for a left-to-right position — `assignEraOrdinalSpans` in `js/app.js`
now leaves them off the Timeline entirely (explicitly nulling their
start/end) rather than guessing. Only one person in the current dataset
(Raphah — no references, no parent, only a child) is excluded by this rule.

**Bar length and inter-era spacing reworked 2026-08-06.** Two related fixes:

1. Era-precision bar length used to be a fraction of the era band's own
   width (16%). Era bands vary hugely (Primeval History spans ~3800
   notional years vs. Exile's 48), so bars in the widest bands ballooned to
   hundreds of "years" long, implying a duration the ordinal placement never
   claimed. Same problem hit the margin kept clear at each band's edges
   (was 8% of the band's width) — on Primeval History that alone was ~300
   years of empty space per side, which compounded into a large visible gap
   before Patriarchal's bars even started, even though the two bands are
   numerically contiguous. Both are now a fixed number of notional years
   (`TIMELINE_ERA_ORDINAL_LIFESPAN_YEARS` = 50, `TIMELINE_ERA_ORDINAL_MARGIN_YEARS`
   = 20 in `js/app.js`), each capped at a fraction of a narrow band's own
   width so they still fit inside it.
2. Separately, ordinal spacing was spreading *every* era-precision person —
   full-tier and stub alike — evenly across the band, but stub entries are
   hidden by default (the "Show name-only entries" toggle). In eras with
   many stubs (Genesis 10's Table of Nations, Genesis 11's genealogy — ~100
   stub entries in Primeval History alone), the handful of visible full-tier
   people ended up positioned as if all those now-invisible stubs still sat
   between them, producing large visible gaps between visible bars (e.g.
   Nimrod stranded far from Abraham). Fixed by spacing only full-tier
   clusters evenly across the band (the visible "spine"); stub-only clusters
   interpolate between their nearest full-tier neighbors by narrative rank,
   so they slot in sensibly when the toggle is switched on without moving
   the full-tier bars.
3. That alone didn't fully fix Nimrod/Abraham — the existing parent-overlap
   re-anchor pass (see `TIMELINE_PARENT_OVERLAP_START_FRACTION` above) was
   still re-anchoring a full-tier "spine" person onto *any* linked parent
   regardless of tier, and most genealogy links are to a stub (Nimrod's
   father is Cush, a stub). That dragged Nimrod off his correct last-in-era
   spine slot back onto wherever his stub ancestors landed, several thousand
   notional years earlier. Fixed by only re-anchoring a spine cluster onto
   an *also-spine* (full-tier) parent; stub clusters still re-anchor onto
   any parent, full or stub, as before.
4. Investigating this also surfaced a real bug in `_build/infer_stub_eras.py`
   unrelated to `js/app.js`: its BFS seed dict let a low-quality
   book/chapter-guessed era silently overwrite a full-tier person's own
   curated `era` (`dict(known_era); .update(high_conf_era)` had the two
   backwards). The corrupted value was never written back for the full-tier
   person's own index entry (full-tier entries keep their authored `era`
   untouched — see below), so it was invisible on that person's own page,
   but it *was* used to BFS-propagate the wrong era to their stub
   relatives — e.g. Abraham, Sarah, and Lot's internally-computed era
   flipped to "Primeval History" (their first_reference starts in Genesis
   11), corrupting era for any stub whose nearest full-tier anchor was one
   of them. Bichri (2 Samuel 20) was one casualty, reached via a duplicate
   `sheba`/`sheba-4` entry with a wrong `first_reference` — see the Name
   Disambiguation section's data-quality note. Fixed by reversing the
   dict-update order so the curated `known_era` always wins.

**Run order note:** whenever `_build/backfill_lifespan_years.py` and
`_build/infer_stub_eras.py` are both re-run, run `infer_stub_eras.py`
*first* — it rebuilds every stub's `timeline` object from scratch and,
before 2026-08-06, discarded any `lifespan_years` already on it. It now
preserves an existing `lifespan_years` value when rebuilding that object,
but running the lifespan backfill last is still the safer order.

**`timeline.lifespan_years` added 2026-08-06.** Genesis (and a few later
books) states many OT figures' total years lived explicitly — "and all his
days were 969 years, and he died" for Methuselah (Genesis 5:27) is the
best-known, but the same pattern covers all of Genesis 5 and 11, several of
the patriarchs, Moses, Aaron, Joshua, and Eli. Unlike the ordinal
left-right *position* (always an estimate — see above), this is a directly
stated fact, so where present it now sets the *length* of an era-precision
person's bar instead of the generic fixed default — `assignEraOrdinalSpans`
extends their bar forward from their ordinal slot (treated as an
approximate birth point) by their actual `lifespan_years`, uncapped, so
e.g. Methuselah's bar renders roughly 19x longer than someone with no
stated age. Sourced only from an explicit "lived N years" statement in the
text (never inferred or estimated) — currently backfilled for Adam, Seth,
Enosh, Kenan, Mahalalel, Jared, Enoch (age at translation, not death),
Methuselah, Lamech (Noah's father, `lamech-2`), Noah, Shem, Arpachshad,
Shelah, Eber, Peleg, Reu, Serug, Nahor (son of Serug), Terah, Sarah,
Abraham, Ishmael, Isaac, Israel/Jacob, Joseph, Moses, Aaron, Joshua, and
Eli — see `_build/backfill_lifespan_years.py` for the full sourced list and
references. Stored on full-tier people's own `timeline` object in
`data/people/<id>.json`; for stub entries (which carry no curated fields of
their own — see the Coverage section above) it lives only in the index's
synthesized `timeline` object, the same "derived index-only aid" precedent
already established for stub `era`/`genealogy`. Re-run
`_build/backfill_lifespan_years.py` (before `generate_static_site.py`)
whenever this list is extended.

- Most Old Testament dates, especially pre-monarchy, are **disputed among
  evangelical scholars themselves** — not just "uncertain" the way an obscure
  missionary's birth year might be uncertain, but genuinely contested by
  competing scholarly frameworks (e.g. the early-date ~1446 BC vs. late-date
  ~1250 BC Exodus debate; differing patriarchal chronologies depending on how
  the genealogies are read). The site must not silently pick one framework and
  present it as settled fact.
- Recommended approach: **default every OT figure to an `era` bucket**
  (Primeval History, Patriarchal, Exodus/Wilderness, Judges, United Monarchy,
  Divided Monarchy, Exile, Post-Exile/Intertestamental, Gospels, Apostolic —
  see the Era Taxonomy note below for `Primeval History`, added 2026-08-01)
  rather than a specific year. Only
  assign a specific year (with the existing Lives of Faith `"c. "`
  uncertainty-prefix convention) where a reasonably solid evangelical
  scholarly consensus exists (e.g. Solomon's temple construction, calculable
  from 1 Kings 6:1 and widely-used regnal chronologies) — and even then, note
  in the entry that the date rests on a particular chronological framework
  rather than stating it as bare fact.
- New Testament dating is comparatively firmer (Roman-era cross-references
  exist) and can follow the existing Lives of Faith `significant_dates`
  pattern much more directly — full dates or `"c. "` estimates as normal.
- The timeline UI itself should visually distinguish "era-only" placements
  from "specific date" placements, since plotting a Judges-era figure at a
  precise x-axis position implies a false precision the underlying data
  doesn't have.

---

## Places / Map (Archaeological and Traditional Sites)

**Custom maps built 2026-09-02 (branch `custom-maps`; supersedes the parked
`places-map` branch, which is to be deleted).** The site draws its own
label-free base maps rather than embedding slippy-map tiles (which would
bring modern labels/borders and an external dependency onto a Scripture
site). Pieces:

- **Coordinates** — `_build/backfill_place_coords.py` → `_build/place_coords.json`
  (force-committed like `link_overrides.json`): a lon/lat + an OpenBible.info
  identification confidence (`0`–`1000`; `0` = a hand-placed approximate
  anchor for a region OpenBible has no entry for) + alternate candidate
  points for disputed sites + (for regions) a `geojson` filename, for ~234
  of the 238 curated places. Matched by name against OpenBible's
  `ancient.jsonl` (fetch with `import_openbible_places.py --refresh`), with a
  hand `OVERRIDES`/`MANUAL` block for the misses. `generate_places.py` reads
  it and writes a `geo` block onto each `data/places/<id>.json` (minus the
  build-only `geojson` key) plus flat `lat`/`lng` onto the index. Re-run
  order: `backfill_place_coords.py` → `generate_places.py` →
  `generate_static_site.py`.
- **Base maps** — `_build/generate_maps.py` (needs `shapely`; **not run by
  CI** — its output is committed and trusted) reads Natural Earth GeoJSON +
  OpenBible region geometry from `_build/maps-source/` (gitignored;
  `--refresh` fetches Natural Earth and, via `refresh_regions()`, every
  region file named in `place_coords.json`). Writes `data/maps.json` —
  per-extent projection params + pre-projected SVG path data for
  land/lakes/rivers and a `regions` map (`{place_id: {t: poly|line, d}}`,
  simplified hard — context outlines, not precise borders) — plus standalone
  `images/maps/<extent>-<style>.svg`. Two extents (`holy-land` 10m coastline;
  `biblical-world` 50m simplified, wide enough for Rome→Susa) × two styles
  (`parchment` matches the site, `plain` a cooler atlas look). Marker/base
  colors are `--map-*` tokens in `css/style.css` (light + both dark blocks),
  never baked into the geometry. Projection:
  `x=(lon-lon_min)*lon_scale`, `y=(lat_max-lat)*lat_scale`.
- **Per-place locator map** — `place_mini_map_html()` in
  `generate_static_site.py` bakes a static SVG into every place page: the
  place plus its ~6 nearest placed neighbours (settlements preferred, ≤2
  regions), on the smallest fitting extent cropped to a local viewBox, with
  the region's dashed outline when the subject is a region. Stdlib-only (no
  shapely in the static generator — CLAUDE.md rule); uses the committed
  `data/maps.json` geometry.
- **Map explorer** (`map.html`, in the sitemap and in the top nav as
  **"Maps"** since 2026-09-02 — it took the nav slot vacated when
  "Connections" was dropped from the main nav; `connections.html` still
  exists and is still linked from the home-page explore grid and
  `place-connections.html`, just not from the nav) —
  `build_map_explorer_page()` (passes `active="map.html"`) +
  `renderMapExplorer()` in `js/app.js`. Pick extent/style, load a preset
  group from `data/map-groups.json` (hand-curated `{id,name,blurb,extent,
  places[]}` plus an optional `journeys[]` — see below); verify every
  `place_id` against the index before adding), then
  click places on the map or in the list to add/remove, and copy a
  `?ext=&style=&places=` link that reopens the selection. `?group=<id>` also
  accepted (used by the mini-map "open in explorer" links and the
  `<noscript>` fallback). Selected regions draw their dashed outline.
  Clicking/tapping a marker opens a pinned inspect card (name, "First
  reference — <ref>" from the per-place JSON, identification confidence, a
  **"View place page →" link to `places/<id>.html`**, and the add/remove
  toggle) with an × / Esc to close; hover still shows a transient preview.
  Two-finger pinch zooms the viewport (mirrors the +/- buttons).
- **Journey overlays (added 2026-09-03).** A group in `data/map-groups.json`
  may carry `journeys: [{label, waypoints:[place_id,...]}, ...]` — dashed,
  arrow-headed route lines drawn in the map explorer (colours from
  `JOURNEY_COLORS` in `renderMapExplorer()`, up to 4, inline stroke so the
  map-image export keeps them). A "Show journey arrows" checkbox appears in
  the rail only for a group that has routes, and is **on by default** when
  such a group is loaded (`applyGroup` sets `state.journeys`); editing the
  selection away from the preset clears it. A small top-left legend names
  each route. Currently populated for `patriarchs` (Abraham, Jacob),
  `exodus-route`, `canaan-conquest`, `davids-rise`, `pauls-world` (the four
  journeys) and `seven-churches`. Keep `waypoints` to what the narrative
  plainly states and inside that group's own `places` list; groups that
  aren't a route (nations-around-israel, divided-kingdom-capitals, etc.)
  have no `journeys` key.
- **Tribal allotments (added 2026-12-12).** The `tribal-allotments` group
  in `data/map-groups.json` shows the Joshua 13–19 territories as shaded
  areas, one region place each: `territory-of-<tribe>` (Manasseh split
  `-east`/`-west`) plus the older `benjamin`. OpenBible has no geometry for
  these, so `_build/build_tribal_territories.py` (force-committed) builds
  them. Each tribe has anchor towns Joshua places in it. Its area is the
  union of those towns' Voronoi cells, computed separately on each side of
  the Jordan and clipped to Natural Earth land minus lakes. The areas never
  overlap, and they are reconstructions, not borders; the group blurb and
  each place's `id_note` say so. Output is `_build/tribal_territories.geojson`
  (force-committed), which `generate_maps.py`'s `region_paths()` merges into
  `data/maps.json`. The map explorer colors these areas with the
  `--tribe-*` palette. `place_mini_map_html()` never shows a `territory-of-*`
  anchor as another place's neighbour. Re-run order:
  `build_tribal_territories.py` → `generate_maps.py` → `generate_places.py`
  → `generate_static_site.py`.
- **Base styles: Parchment, Plain, and Terrain** (added 2026-09-02).
  "Terrain" (`data-mapstyle="topo"`, button labelled "Terrain") composites a
  real shaded-relief raster over a warm topographic palette. Pipeline:
  `generate_maps.py` fetches Natural Earth's public-domain "Shaded Relief,
  high res" grey hillshade (`SR_HR.tif`, `--refresh`, ~44 MB, gitignored
  under `_build/maps-source/`), crops it per extent (equirectangular →
  equirectangular, so a lon/lat box crop + non-uniform resize is exact),
  normalises it so flat ground sits at mid-grey and flattens water to
  mid-grey via a `shapely.contains_xy` land mask (PIL polygon fill is NOT
  reliable on coastlines this convoluted — it silently inverts), and writes
  `images/maps/relief-<extent>.jpg` (committed; ~70–210 KB) plus a `relief`
  filename key per extent in `data/maps.json`. The client draws it as an
  `<image class="map-relief">` inside the zoom `<g>`, above the land path;
  `.map-relief { mix-blend-mode: soft-light }` in `css/style.css` means the
  one neutral raster works in light and dark (flat/water areas are a
  soft-light no-op, so only real terrain modulates the themed
  `--map-land`). Mini-maps and the no-JS fallback are unaffected (still
  parchment/plain). Holy-land relief is soft (Natural Earth's grey
  hillshade is only ~60 px/°) — acceptable as context, not precision, same
  as the region outlines.
- **SEO / AI positioning (2026-09-02):** the maps are deliberately framed as
  *free, copyright-free, customizable maps of the biblical world* — that
  phrasing is a distinct search/AI-discovery angle, not just internal
  description. Reflected in: `map.html`'s `<title>`-adjacent meta description
  + OG/Twitter description and its `page-intro` copy (in
  `build_map_explorer_page()`); the `places.html` intro's link to the
  explorer; a **Map explorer** entry and a Natural Earth / OpenBible.info
  line in the Sourcing section of `llms.txt`; and a maps bullet in
  `about.html`'s Sources list. Keep this wording ("no copyright claimed, no
  attribution required", "no modern country labels or borders", "public-domain
  Natural Earth geometry") consistent if the copy is revised — it is the
  point of difference from every tile-based Bible map.
- **Full/family description toggle on place pages (2026-09-04).** A
  full-tier place's `description` and `family_friendly_summary` now render
  in the same tabbed control as a person page's `adult_story`/
  `family_friendly_summary` toggle (`place_story_tabs_section()` in
  `_build/generate_static_site.py`, reusing `story_panel_html()` and the
  `.story-tabs-*`/`.story-panel` CSS/JS as-is) — replacing the old
  always-visible description plus a collapsed `<details class="family-
  friendly">` disclosure. Shares the person-page version's `initPersonStory()`
  JS and its `preferred-story-version` localStorage key, so a visitor's
  choice carries across both person and place pages. Labelled "Full
  Description" / "Family Version" rather than person pages' "For Worship &
  Teaching" wording, since a place has no worship/teaching framing. The old
  `details.family-friendly` CSS rule was removed as dead code.
  **Fallback added 2026-09-05:** `place_story_tabs_section()` renders a
  plain always-visible `<div class="story-text place-description">`
  (person-linked, no tabs, no Copy/Read-Aloud footer) for a full-tier place
  with no `family_friendly_summary`, instead of a tab pair whose "Family
  Version" panel would be empty (and blank entirely for a visitor whose
  stored `preferred-story-version` is "family"). All 127 full-tier places
  now carry a `family_friendly_summary` (the last 106 were written
  2026-09-05, ~40-90 words each, same 8-and-up retelling rules as a
  person's — honest in general terms, no adult content), so every full-tier
  place currently gets the real tabbed control; the fallback stays in place
  for any future full-tier place added without one.
  **CI-drift bug found and fixed 2026-09-06:** those 106 summaries were
  written straight into `data/places/*.json` (and the rendered
  `places/*.html`) but never added to `_build/places_data.py`, whose
  per-entry `ff=` key is what `generate_places.py` emits as
  `family_friendly_summary` (only the original 21 major places carry `ff=`
  there). So every CI run — which regenerates from `places_data.py` — was
  stripping the 106 back out and failing the `git diff --exit-code` drift
  check (red since the 2026-09-05 commit). Fixed by making
  `generate_places.py` read the existing `data/places/<id>.json` on disk
  before overwriting and preserve any `family_friendly_summary` already
  there (`c.get("ff") or existing_ff.get(slug)`), the same
  "generator preserves a committed curated value on regen" pattern
  `infer_stub_eras.py` uses for `lifespan_years`. `data/places/` is
  committed, so a clean checkout still has the summaries for the generator
  to pick up. Proper long-term fix (not done): migrate the 106 texts into
  `places_data.py` as real `ff=` entries.

**Full OpenBible.info gazetteer merge, wired into main 2026-09-11.** This
step (importing every named place in the Protestant canon, not just those
tied to a person's story or hand-curated in `places_data.py`) was built on
an earlier, abandoned `places-map` branch but never actually made it into
main's Places feature — a gap discovered when Cherith and Zarephath turned
out to be missing despite Elijah being a full-tier person, since his
`geographic_setting` never names either place. `_build/import_openbible_places.py`
(force-committed, along with its vendored trimmed source
`_build/openbible-source/ancient.slim.jsonl`, same "committed input, CI does
not regenerate it" pattern as `place_coords.json`; re-run with `--refresh`
to refetch from upstream) reads OpenBible.info's Bible-Geocoding-Data
(CC BY 4.0) and writes `data/places_gazetteer.json`; `generate_places.py`
merges it in at lowest priority (`curated.setdefault` — hand curation in
`places_data.py` always wins). Places went from 227 (127 full / 100 stub)
to 1,182 (127 full / 1,055 stub) — every new entry a name-only stub, same
`noindex,follow` + out-of-sitemap treatment as a stub person page. New
`type` values `river`/`spring`/`island` added to both `PLACE_TYPE_LABELS`
maps (`generate_static_site.py`, `js/app.js`); `place-connections.html`'s
graph now filters place nodes to those with a person edge, so the ~955
disconnected gazetteer stubs don't flood the picker.

**Data bug found and fixed during the merge:** OpenBible's cross-translation
alt-name collapse (`collapse_alt_names()`) had listed one curated place's
own name as an "alt spelling" of a different, separate gazetteer place in
36 cases — e.g. "Babylon" (the city, already curated) as an alt name of the
new gazetteer stub "Babylonia" (the region). Left as-is, this would have
made the in-prose place linker (`link_place_mentions.py`'s `name_index`,
keyed by lowercased name *and* alt_names) treat every existing unambiguous
mention of "Babylon" as ambiguous between two different places, silently
dropping links that worked before the merge (caught via a diff on
Abednego's page). Fixed in `import_openbible_places.py`: a gazetteer
entry's collapsed alt names now drop anything that collides (case-
insensitive) with an already-curated place's own name or alt_names, before
being written to `places_gazetteer.json`.

As a side effect, ~88 existing person pages gained new, legitimate in-prose
place links (e.g. Abraham → Haran/Moriah, Belshazzar → Babylon/Jerusalem/
Medes) simply because more of the places they already mention by name now
exist as linkable entries. **Not done as part of this pass:** Elijah's own
`adult_story` doesn't name Cherith or Zarephath, so his page still doesn't
link to either — adding them to the prose (or his `geographic_setting`) is
a content-writing task, not a data-pipeline one.

**Gazetteer stubs get a per-page locator map, but stay off the main map
explorer (2026-09-11).** The full OpenBible.info source file
(`_build/openbible-source/ancient.jsonl`, ~11 MB, gitignored, fetched via
`import_openbible_places.py --refresh`) carries a `lonlat` for most records
even though the trimmed `ancient.slim.jsonl` used for the gazetteer import
above drops it. `_build/backfill_gazetteer_place_coords.py` (new, force-
committed like `place_coords.json`) joins the ~955 gazetteer slugs back
against the full file by friendly_id (falling back to scanning numbered
variants "Name 1".."Name 8" for two cases: a single surviving verse-bearing
instance that happens to carry a number, e.g. Bether/Joktheel; and
`import_openbible_places.py`'s `COLLAPSE_INSTANCES` merge, e.g. Red Sea/
Holy Place/Most Holy Place, which loses the specific friendly_id needed for
a direct lookup) and writes `_build/gazetteer_place_coords.json` — 951 of
955 placed; the 4 misses (Azazel, Bamah, Biziothiah, Nohah) have no
resolvable point in OpenBible at all and are left with no `geo`, same as
any other place lacking coordinates.

Andrew asked specifically for this to give each name-only place's *own*
page a locator map without suddenly covering `map.html`'s default view in
~950 new dots. So `generate_places.py` reads the new file at lowest
priority (`PLACE_COORDS.get(slug) or GAZETTEER_COORDS.get(slug)`) and
writes the resulting `geo` block onto the gazetteer stub's
`data/places/<id>.json` — which is enough for `place_mini_map_html` to
render that place's own locator map — but the index-writing step only
copies a flat `lat`/`lng` onto `data/places-index.json` when the slug has a
*curated* coordinate (`e["place_id"] in PLACE_COORDS`), not a gazetteer-only
one. Since the map explorer's "placed" list and its default all-locations
view are both built from that index (`js/app.js`'s `renderMapExplorer`),
this keeps the main map exactly as it was (still 224 curated placed
entries) while every gazetteer stub with a resolved point (951 of 955) now
gets its own mini-map — including Cherith and Zarephath, the Elijah-related
gap noted in the gazetteer-merge entry above. A gazetteer place could still
be added to the main map deliberately later (e.g. named in a
`map-groups.json` preset) — that would need promoting its coordinate into
`place_coords.json` (or the index logic revisited), not just existing as a
`GAZETTEER_COORDS` entry.

Re-run order when `data/places_gazetteer.json` changes:
`backfill_gazetteer_place_coords.py` → `generate_places.py` →
`generate_static_site.py`.

**Unnamed individuals connected to a place (added 2026-09-25).** Some
figures Scripture narrates in real detail are never given a name, but are
distinctly identified with one place — the widow of Nain, the Philippian
jailer. These now render in the "People connected to `<Place>`" section
alongside named people, but with no link (there is no person page to link
to). Data lives in `_build/place_unnamed_people.py`'s `UNNAMED_PEOPLE`
dict (`{place_id: [{"title", "role", "references"}, ...]}` — sibling to
`place_people_roles.py`'s `ROLES`, force-committed the same way),
consumed by `generate_places.py` into each place's `unnamed_people` array,
and rendered by `place_related_people_html()` in
`generate_static_site.py` (`_unnamed_person_li()`, appended after any
named/curated-role entries, before the trailing "Also named in Scripture
at..." sentence). `title` is Scripture's own descriptive designation
(e.g. "the widow of Nain"), never an invented proper name — same rule as
every other field under Factual Accuracy. `role`/`references` follow the
same no-verse-quotation rule as `ROLES` (paraphrase only, per Bible
Version Handling — no verse text, in any translation, anywhere on the
site). First pass covers 20 people across 16 places (Nain, Philippi,
Region of the Gerasenes, Shechem/Sychar, Golgotha, Siloam, En-dor,
Gethsemane, Bethel, Emmaus, Capernaum, Tyre, Cana, Lystra, Bethesda,
Jerusalem) — all already existed in the dataset (the 2026-09-11 full
gazetteer merge already covers essentially every named place in the
Protestant canon), so no new places needed to be added; deliberately not
exhaustive, following the same bar as the two examples above (a fixed,
textually explicit location) — skipped are figures with no fixed named
location (the rich young ruler, the Ethiopian eunuch met "on the road"),
groups rather than individuals (the magi, the ten lepers), and parable
characters never claimed as historical (the good Samaritan). Extending
this list further is a reasonable follow-up; re-run `generate_places.py`
then `generate_static_site.py` after any change.

**People groups on their home place page (added 2026-10-07).** Rather
than a separate section of the site, a people group Scripture ties to a
land or city gets a short write-up on that place's page. Eleven so far:
Samaritans (Samaria), Moabites, Edomites, Ammonites, Midianites,
Canaanites, Arameans, Gibeonites, Galileans, Philistines, and Amalekites.
The Philistines are on `philistine-territory`. A separate `philistia`
stub for the same land was merged into it on 2026-10-07 and deleted:
`generate_places.py`'s `NORM` now maps a "Philistia" `geographic_setting`
to Philistine Territory (so `goliath` and `ishbi-benob` attach there),
its Exodus 15:14 reference moved over, and its `place_coords.json`,
`maps.json` region and `map-groups.json` entries went with it. The
generator doesn't prune stale output, so `data/places/philistia.json`
and `places/philistia.html` were removed by hand. `amalek` was promoted to full (`FORCE_FULL_MINOR`)
for its section. Its own description covers the land, and the section
covers the people. Data lives in
`_build/place_people_groups.py`'s `PEOPLE_GROUPS` dict
(`{place_id: {"name", "desc", "ff"}}`, force-committed like
`place_unnamed_people.py`). `generate_places.py` emits it as a
`people_group` object on `data/places/<id>.json`, and
`place_story_tabs_section()` renders it as an `<h3 class="story-subheading">`
section inside *both* the Full Description and Family Version panels, so
the one toggle (and Copy / Read Aloud) covers it. Same rules as the place's
own `desc`/`ff`: ≤250 / ≤150 words, references only, no verse text. A
disputed origin is stated as disputed in the prose itself, and
extra-biblical background is labeled. Full-tier places with a
`family_friendly_summary` only (`generate_places.py` warns otherwise), so
a group whose home page is still a stub needs that place promoted first. Groups with no home
place (Pharisees, Sadducees, Levites, Rechabites…) are out of scope for
this mechanism.

**Place name meanings (added 2026-10-10).** A place's `name_meaning`
(`{"meaning", "term"?, "sources": [...]}`) renders under its alt names on
the place page: "Name means “house of bread”", then the source. Unlike a
person's, the meaning is **quoted verbatim** from Hitchcock's Bible Names
Dictionary, never paraphrased. Each `hitchcock` source keeps the exact
entry line(s) (`"Beth-lehem, house of bread"`, or both lines of a
cross-reference such as `"Babylon, same as Babel"` → `"Babel, confusion;
mixture"`), which the page prints in quotation marks with a CCEL
`#:~:text=` link. It covers **stub places too**, because a quotation from a
public-domain reference work isn't generated content. `term` is set when
only the core of the name matched ("Mount Carmel" → “Carmel” means…). A
`scripture` source cites a verse where the text itself explains the name
(Genesis 11:9 Babel, Joshua 5:9 Gilgal; same explicit-only bar as people's
`SCRIPTURE_EXPLAINED`). Where the verse's own meaning differs from
Hitchcock's (Siloam, which he sends to "Shilhi, bough"; Baal-perazim) or he
has no entry (Akeldama, Perez-uzzah), `SCRIPTURE_MEANINGS` supplies the
meaning and Hitchcock is left out. Coverage: 801 of 1,182 places (126 of
138 full). Built by `_build/backfill_place_name_meaning.py` (caches CCEL's
text in gitignored `_build/hitchcock-source/`, `--refresh` refetches) →
`_build/place_name_meanings.json` (force-committed, read by
`generate_places.py`, so CI regeneration keeps it). Re-run order:
`backfill_place_name_meaning.py` → `generate_places.py` →
`generate_static_site.py`.

- Still to do:
  - Consider offering the standalone `images/maps/<extent>-<style>.svg` base
    maps (and the relief JPEGs) as an explicit **download** on `map.html` —
    "download a blank Bible map" is the strongest form of the copyright-free
    angle and those files are already built and committed, just unlinked.
  - OpenBible region geometry is coarse (context outlines only); a true
    relief/hillshade from a DEM would sharpen the holy-land view if wanted.

Lives of Faith has two related concepts: a `memorials` array per person
(gravestones, statues — confirmed physical locations) and a separate
`places.json` (museums/archives not tied to one person), both rendered on
`map.html`. For this project:

- **Per-person memorials mostly don't apply**, as already noted under
  Coverage and Two-Tier Depth — most biblical figures have no confirmed
  burial site. Where a **traditional** site is well-known and visited (Tomb
  of the Patriarchs at Hebron, traditional Tomb of David, Garden Tomb vs.
  Church of the Holy Sepulchre for the resurrection site), it may be
  included, but the entry must state plainly that it is a *traditional* or
  *disputed* identification, not an archaeologically confirmed one — and
  where two traditions compete for the same event (as with the two
  resurrection-site candidates), include both rather than silently picking a
  side, the same principle as the "disputed identification" rule under
  Factual Accuracy above.
- **A `places.json`-equivalent for archaeological/biblical-geography sites**
  is a stronger fit here than it was for Lives of Faith, and worth building
  deliberately rather than as an afterthought: excavated sites tied to
  biblical narrative (Jericho, Capernaum, Megiddo, Masada, Corinth, Ephesus,
  the Areopagus in Athens, Bethlehem's Church of the Nativity), and major
  museum holdings relevant to the text (e.g. the Shrine of the Book at the
  Israel Museum for the Dead Sea Scrolls). Same `type` + `open_to_public`
  pattern as Lives of Faith's places schema, plus a new field distinguishing
  **archaeologically confirmed** identification from **traditional/disputed**
  identification — this distinction needs to be visible on the map itself,
  not just buried in body text, given how many biblical site identifications
  are genuinely contested among scholars.

---

## Site Architecture

Same pattern as Lives of Faith — flat static site, GitHub Pages, no backend,
all data in JSON, client-side filtering — with one change made up front
based on Lives of Faith's own scaling analysis (2026-07-30): **do not fetch
one monolithic people.json on every page load.** At 3,000 entries that file
would run 14–16MB even with light stub entries. Instead:

- A small **index file** (id, name, alt_names, tier, testament, topics —
  enough for search/filter/list views) loaded on every page.
- Full entry data (`adult_story`, `family_friendly_summary`, `image`,
  `genealogy`) fetched per-person only when a person's page is opened.

```
/
├── index.html          ← home page + search/filter UI
├── person.html         ← full-entry template page
├── about.html
├── css/style.css
├── js/app.js
├── data/
│   ├── people-index.json     ← lightweight, loaded everywhere
│   ├── people/[person_id].json  ← full entry, fetched on demand
│   └── connections.json      ← genealogy + narrative edges
└── images/portraits/
```

(Chunking strategy decided 2026-07-30: one file per person, as shown above —
not sharded batches. Simpler cache/invalidation behavior and smaller diffs
per content update outweigh the extra file count at this scale.)

### Static pre-rendering for SEO / LLM-search crawlability (decided 2026-07-31)

Person content (`adult_story`, `family_friendly_summary`, genealogy, etc.) was originally
rendered entirely client-side by `js/app.js` fetching `data/people/[id].json`
into `person.html?id=[id]`. Googlebot executes JavaScript so this worked for
Google, but most LLM-search crawlers (GPTBot, ClaudeBot, PerplexityBot,
CCBot, and similar) fetch raw HTML and do not run JavaScript — they would
see an empty "Loading…" page for every person entry, i.e. the site's core
content would be invisible to them.

Fixed by pre-rendering: `_build/generate_static_site.py` (stdlib-only
Python, no dependencies) reads `data/people.json` + `data/people/*.json` +
`data/connections.json` and generates one fully-baked static HTML file per
person at `people/[person_id].html` — real story text, per-person
`<title>`/meta description/OG/Twitter tags, a canonical URL, and a
schema.org `Person` JSON-LD block (including `parent`/`children`/`spouse`
links resolved to sibling person pages, since genealogy is the site's core
differentiator). It also regenerates `sitemap.xml` and the static fallback
`<a class="person-card">` grid embedded in `people.html` between
`STATIC_PERSON_GRID_START`/`_END` markers, so the browse/list page is
crawlable without JS too — `renderIndexPage()` still re-renders that grid
client-side on load for interactive filtering, with no visible difference
for JS-enabled visitors.

Consequences for the file layout above:
- Canonical person URL is now `people/[person_id].html`, not
  `person.html?id=[person_id]`. `person.html` is now a thin JS + meta-refresh
  redirect shim (`noindex, follow`) kept only so old `?id=` links still land
  somewhere; **do not** treat it as the template to extend for new person-page
  features — extend `_build/generate_static_site.py`'s render functions
  instead, mirroring whatever markup/CSS classes are used.
- Generated static output is committed locally with its source-data changes.
  `.github/workflows/build.yml` runs the generator on every push to `main` and
  fails if `people/`, `sitemap.xml`, or `people.html` differs afterward. It
  validates only and never commits or pushes. This avoids bot-created remote
  commits while keeping deployment as plain branch-served GitHub Pages.
- Static generation must remain deterministic so a clean checkout regenerates
  byte-for-byte identical output. The pre-renderer uses the first devotional
  entry, while client-side code may rotate entries for visitors. Sitemap output
  omits volatile build-date metadata.
- `robots.txt` explicitly allows `*` plus a belt-and-suspenders explicit
  `Allow: /` for named AI/LLM crawlers, and points to `sitemap.xml`.
- Whenever `data/people.json`, `data/people/*.json`, or `data/connections.json`
  changes, re-run `python3 _build/generate_static_site.py` before committing
  and include all resulting `people/`, `sitemap.xml`, and `people.html` changes
  in the same commit. CI rejects drift from the source JSON. The same applies
  to `data/places/*.json`, `data/maps.json`, and `data/map-groups.json` →
  `places/`, `places.html`, `map.html` (CI's drift check covers these too).

**SEO/AI-crawlability additions (2026-08-16):**
- **`llms.txt`** at the site root — a plain-Markdown summary + key-page index
  for LLM crawlers, following the emerging (non-standardized) `llms.txt`
  convention. Hand-maintained, not generated; update it when top-level pages
  are added/removed or the content model changes.
- **Stub person pages are `noindex, follow`** (`build_person_page` in
  `_build/generate_static_site.py`) and excluded from `sitemap.xml` — 2,253
  single-reference genealogy-listing pages with no narrative content, kept
  crawlable (so the genealogy graph stays reachable/linkable) but not asked
  of Google to index as standalone search results. Full-tier pages are
  unaffected (still indexed, still in the sitemap). This follows Google's
  own guidance of not listing noindexed URLs in a sitemap.
- **`BreadcrumbList` JSON-LD** added site-wide: person pages (Home > People >
  {Name}), church pages (Home > Churches [> {Church}]), chart pages (Home >
  Charts [> {Chart}]), and the other hand-authored top-level pages (People,
  Timeline, Connections, Quiz, About — each a two-crumb Home > {Page}). Person
  pages carry the breadcrumb as a second `<script type="application/ld+json">`
  block alongside the existing `Person` block rather than merged into one
  `@graph`, matching the site's existing one-block-per-concept JSON-LD
  pattern. New chart-page builders should follow the same
  `breadcrumb_json_ld()` helper.
- Confirmed (not changed): the live site already exclusively serves
  `images/portraits2-web/` (resized, branded JPEGs) for anyone with a
  stained-glass portrait — `resolve_portrait_file()` in the generator and
  `portraitImg()` in `js/app.js` both prefer it over the 1024px lossless
  `images/portraits2/` source, and nothing in `*.html`/`*.js`/`*.css`
  references `images/portraits2/` directly. The full-resolution PNGs remain
  on disk solely for the private Facebook/Instagram posting pipeline
  (`_build/fb/`, gitignored) — not for the website itself.

### In-prose person cross-links (added 2026-09-01)

Person names mentioned inside `adult_story` / `family_friendly_summary` are
linked to the mentioned person's page (`people/<id>.html`) by
`_build/link_person_mentions.py`, imported by `generate_static_site.py` and
threaded through `story_panel_html`. This is separate from, and additional
to, the Connections section and the "Other people named X" grid — it lets a
reader move through Scripture's web of people from the narrative itself.

Deliberately conservative, because a wrong cross-link on a Bible-reference
site is worse than no link (see Factual Accuracy above). A mention is
linked only when it is unambiguous:
- Parenthetical Scripture citations (`(1 Samuel 16:1-13)`, `(Luke
  1:32-33)`) are masked out first, so a book name that is also a person
  name (Luke, Samuel, John) is never linked from inside a citation.
- A name belonging to exactly one **full-tier** person links to them.
- A name that matches the subject's own curated `genealogy` kin
  (father / mother / spouse / child) links to that relative — even a stub
  ("Baasha, son of **Ahijah**") — since Scripture routinely introduces a
  person as "X son of Y" and Y is then only a name. Skipped when another
  full-tier same-name person is *also* a graph neighbour of the subject,
  so "Joseph" in Mary's story stays her husband, not her son Joses
  (reason `kin`, added 2026-09-07).
- A name shared by several people links when exactly one namesake is
  **both** a `connections.json` graph neighbour of the subject **and**
  full-tier (this keeps "Nathan" in David's story off David's infant son
  Nathan, a stub); failing that, when exactly one **full-tier** namesake
  is named in a Bible chapter the subject's own `references` also cover
  (reason `reference`, added 2026-09-07 — two same-named people in the
  same chapter are almost always that passage's two actors; correctly
  splits e.g. Joshua son of Nun from Joshua the high priest, Herod the
  Great from Herod Agrippa).
- A word that is one of the subject's own `name`/`alt_names` is left plain
  (e.g. "Saul" in Paul's story, "Abram" in Abraham's).
- **Stub pages are not auto-linked from a bare name match** — many stubs
  carry a place/nation name (Gibeon, Sidon, Put, "Ark") that collides with
  ordinary prose. The `kin` rule above is the one exception (it is
  anchored to the subject's own genealogy, not a bare collision); any
  other genuinely wanted stub link goes in the overrides file by name.
- Only the first mention of each person per story panel is linked.
- A stopword list drops the divine names, common theological nouns,
  nations/peoples, and titular names used generically (`pharaoh`,
  `caesar`, `aram`, `baal`, `immanuel`).

`_build/link_overrides.json` maps a lowercased name to a specific
`person_id` (or to `null` to force it to stay plain text) for names whose
famous holder overwhelmingly dominates running prose and whose
alternatives are minor/stub (currently: jeremiah, jacob, daniel, samuel,
joab, absalom, elijah, ezra, nehemiah, nathan, uriah, miriam). Genuinely
contested names (John, Mary, Joseph, Joshua, Herod, Zechariah) have no
`link_overrides.json` entry, but the `kin` and `reference` rules above
still resolve them per-page where the subject's own genealogy or
references make the referent unambiguous. Only add an override mapping
when one holder is clearly dominant in *all* running prose — verify each
against the actual entries first.

`_build/audit_person_links.py` (gitignored-dir but force-committed, like
`generate_disambiguation.py`) dumps every link decision plus the
still-ambiguous mentions to TSV in `_build/` for review — re-run it after
editing the overrides. Rendered as `<a class="story-link">` (dotted
underline; `js/app.js`'s Copy / Read-Aloud handlers use `.innerText` so
they still yield clean prose). Deterministic, so CI stays reproducible.
Current pass (2026-09-07): ~4,400 links across 658 full-tier pages
(up from ~2,900 when the `kin` / `reference` rules were added). Re-run
`generate_static_site.py` after any change to the linker, the overrides,
or the story text of a full-tier person.

**In-prose place cross-links (added 2026-09-04, extended 2026-09-07).**
Same mechanism, sibling module `_build/link_place_mentions.py`, linking to
`places/<id>.html` instead. Threaded into
`link_person_mentions.link_paragraph` — a capitalised word is tried as a
place when it did *not* resolve to a person mention, **or** when it
resolved only to a bare same-name person ("unique") while a place is
tied to the subject by a curated signal (so "Tirzah" in a king's story
is the capital city, not Zelophehad's daughter of the same name).
Rules:
- **Stub place targets are allowed** (unlike the person linker) — stub
  place pages are thin but real, and "link every location" is what the
  site wants here; the person-name collision guard below is what keeps
  the dangerous cases out.
- A word named in the subject's own curated `geographic_setting` links to
  that place even when the word also matches a person's name — the
  strongest, most tightly-curated signal (so "Canaan" in Abraham's story,
  "Moab" in Ruth's, "Judah" in a Judean king's link to the place).
- Otherwise **a word that matches any person's name or alt-name (any
  tier) is not linked as a place** — this keeps a tribal/national eponym
  ("Dan", "Edom", bare "Judah" on a page whose `geographic_setting` does
  not name it) unlinked rather than guessed.
- A name shared by several places is disambiguated by
  `data/place-connections.json` graph-neighbour first, then by a Bible
  chapter shared with the subject's own `references`.
- Only single-token place names/alt-names are indexed; first mention per
  panel; citations masked out first.
- `_build/link_place_mentions.build_context` now takes the whole
  `link_person_mentions` context dict (for `refs_by_id` / `geo_by_id`),
  not just its `name_index`.

**Place *detail* pages now link too (2026-09-07).** A place's
`description` / `family_friendly_summary` were previously run through the
person linker only, with no place context and no subject signals.
`place_story_tabs_section` / `story_panel_html` now pass `place_link_ctx`
and `subject_kind="place"`; `link_paragraph` then builds a `subject_sig`
from the place's own `related_people` (as `kin` + graph `adj`) and its
`references`, so the `kin` / `connection` / `reference` rules resolve
people *and* other places on a place page (Jerusalem, Galilee, Babylon,
Assyria, Saul, Joshua, the Bethany sisters, Paul's-journey cities…).
`link_place_mentions.classify(..., subject_is_place=True)` skips the
person-only `geographic_setting` / graph lookups and resolves
place&harr;place links by unique name or shared chapter only.

This pass: ~2,900 place links on person pages (up from ~1,300), plus
~200 links now on place-detail pages. Data touched so a handful of
sentences resolve correctly: `data/places/ramah.json` and
`data/places/bethel.json` gained `references` (via `places_data.py`);
`terah` / `keturah` added to `link_overrides.json` (unique-holder
stubs); `deborah-2` (the judge) gained `"Bethel"` in
`geographic_setting` so "Deborah judged Israel near there" on the Bethel
page no longer resolves to Deborah the nurse. **Known pre-existing data
bug surfaced, not fixed:** `naaman` and `naaman-2` are both full-tier
with the 2 Kings 5 Syrian-commander story, and `naaman`'s `references`
are actually the Benjaminite Naaman's (Genesis 46:21) — a conflation of
the kind in the Name Disambiguation section; links land on a page with
the right story regardless. Re-run `generate_places.py` then
`generate_static_site.py` after any change to either linker or to story
text.

### Progressive Web App (PWA) support (added 2026-09-04)

The site is installable to a phone's home screen as a standalone app.
Pieces:
- **`manifest.json`** at the site root — name/short_name/description,
  `display: "standalone"`, `background_color`/`theme_color` matching the
  site's `--color-bg`/`--color-accent` CSS tokens, and an `icons` array
  (192/512px, both `"any"` and `"maskable"` purposes).
- **Icons** — `images/icon-192.png` / `images/icon-512.png` (the latter
  already existed on disk, unused, since the original 2026-07-30 branding
  batch; the 192px version and both maskable variants were generated from
  it, cropped to content and padded to keep the artwork inside the
  maskable safe zone). Regenerate by cropping `images/icon-512.png` to its
  content bounding box and re-centering at ~55% scale on an opaque white
  canvas if the source icon is ever redrawn.
- **`sw.js`** (root) — a deliberately minimal service worker: network-first
  for page navigations (so visitors always get current content when
  online — this site's data changes far too often for a cache-first
  navigation strategy), cache-first with background refresh for a small
  static shell (CSS/JS/manifest/icons), so installability criteria are met
  and there's a basic offline fallback. Registered from `js/app.js` (top of
  file, guarded by `"serviceWorker" in navigator`).
- **Every page `<head>`** carries `<link rel="manifest">` plus a
  `theme-color` meta and the `mobile-web-app-capable`/
  `apple-mobile-web-app-*` meta tags (Android and iOS use different meta
  tag prefixes for the same "installed app" behaviors, so both are
  present). Baked into all 13 head-template blocks in
  `_build/generate_static_site.py` and into the hand-authored top-level
  pages (`index.html`, `about.html`, `connections.html`, `people.html`,
  `place-connections.html`, `quiz.html`, `timeline.html`, `person.html`) —
  add the same block to any new hand-authored page's `<head>`, and to any
  new generator head-template if one is ever split out from the existing
  13.
- `apple-touch-icon.png` (180px) already existed and needed no change —
  iOS reads it independently of the manifest.

### Markdown document convention

Every Markdown file must start with a top-level title followed immediately by
a `## Scope` section explaining what the document governs or describes.

---

## Quiz

`data/quiz.json` holds the question bank behind `quiz.html` and the home
page's "Quiz Question" box (`js/app.js`'s `loadQuiz`/`renderQuizPick`/
`buildDefaultQuizSheet`). Each question carries a `difficulty` (1=Easy,
2=Medium, 3=Hard) and a `topic_id` linking back to the person it's about.
The **default** experience — home page box and the quiz builder's initial
max-difficulty filter (`getPreferredQuizDifficulty` defaults to 1) — shows
only difficulty-1 (Easy) questions unless a visitor explicitly raises the
difficulty, so difficulty-1 quality directly shapes most visitors' first
impression of the site.

**Rules for difficulty 1 ("Easy") questions (decided 2026-08-10):**
- **Well-known character only.** An Easy question's `topic_id` must be a
  Bible figure an average visitor — not just a biblically literate one —
  would already recognize by name and story: Abraham, Moses, David, Ruth,
  Peter, Paul, and figures of that same fame tier. Being "major"/full-tier
  or having 3+ real references (the `devotionals`-eligibility bar — see
  [[feedback_devotionals_eligibility]]) is not sufficient on its own —
  that bar still let in many genuinely obscure figures (Barzillai, Ittai
  the Gittite, Tertius, Onesiphorus, Sosthenes, Hymenaeus and Philetus,
  minor kings like Pekahiah/Shallum/Zimri) whose *questions* were easy to
  answer once you already knew the fact, but whose *characters* are not
  well known — that combination doesn't belong in Easy. A person can be
  full-tier and still never have an Easy-difficulty question; that's
  expected, not a gap to fill.
- **8-year-old reading level.** Question and answer text must use short
  sentences and plain, concrete vocabulary — no theological jargon
  (`"discern between good and evil"` → `"know right from wrong"`), no
  Hebrew/Greek terms left unglossed (`Nehushtan`, `seraph`, `El Roi`
  without a plain-English gloss), no clinical/legal words a child
  wouldn't use (`"leprosy"` → `"skin disease"`, `"insurrection"` →
  describe the crowd's choice instead of naming the charge). The same
  phrase should read naturally aloud to an adult and a child, the same
  register already required of `devotionals` phrasing (see
  [[feedback_devotionals_voice]]) — simplifying for age is not an excuse
  to write childishly or lose factual precision, just to avoid words a
  fourth-grader hasn't met yet.
- **Content, not just vocabulary, must fit the audience.** An Easy
  question about a well-known figure can still fail this bar if the
  *fact* itself is adult content the `family_friendly_summary` rules
  (see Coverage and Two-Tier Depth above) would keep out of a child-aimed
  telling — e.g. an original Easy question asked what David did while
  Bathsheba's husband was at war and answered with the affair itself.
  Replace this kind of question with a different Easy-appropriate fact
  about the same well-known person rather than softening the wording of
  the same explicit fact.
- Medium (2) and Hard (3) questions are not held to either rule — that's
  where the site's obscure-figure and harder-fact questions belong, and
  where "well known but hard" questions about famous people (exact verse
  numbers, minor chronology) should live too.
- When adding new quiz questions going forward, apply both rules before
  ever tagging a question `difficulty: 1` — don't add an Easy question
  for a person and rely on a later audit pass to catch it.

---

## Human Review System

Same badge system as Lives of Faith, full-tier entries only:
- ✅ Reviewed for accuracy — `human_reviewed: true`
- ⚠️ AI-generated content — not yet human reviewed — `human_reviewed: false`

Stub entries display no badge (nothing generative was produced beyond a name
and a reference).

---

## What's New Feed

Same concept as Lives of Faith's `data/whats-new.json` + home-page sidebar box
— a short, factual, most-recent-4-shown feed of site changes (new features,
not routine content additions). Carries over essentially unchanged:
ISO-dated entries with a short title, a target page, and a one-sentence lowercase
description. Not urgent for initial build — this is a nice-to-have once the
site has shipped its first few real features, not part of the seed-set proof
of concept. If Lives of Faith's git-history-driven auto-drafting script
(`_build/generate_whats_new.py`) turns out to work well there, it's a
reasonable candidate to port later rather than reinvent — revisit once this
project has its own commit history to draft from.

---

## Social Media (Facebook / Instagram) — Planned, Not Yet Live

Andrew does not have Facebook or Instagram pages set up for this project
yet, but intends to add them. **Do not attempt to build or configure a
social scheduler until both pages exist.** When they do, the architecture
should mirror Lives of Faith's private `_build/fb/` pipeline (gitignored,
never pushed to GitHub, daily on-this-day/city-fallback posting pattern) —
extended to cover Instagram as a new platform this project's pipeline needs
to support that the original never did. Revisit this section once page IDs
exist.

---

## Reliable Sources

- **The biblical text itself** (NASB primary) — the source for all
  narrative content and factual claims about a person.
- **Easton's Bible Dictionary**, **Smith's Bible Dictionary**, **ISBE**
  (International Standard Bible Encyclopedia) — all public domain — for
  historical/cultural background supplementing the text.
- **Hitchcock's Bible Names Dictionary** (Roswell D. Hitchcock, 1869, public
  domain) — the primary source for the `name_meaning` field (see the JSON
  Schema section above).
- **Wikipedia** — background/context only, never as the source of narrative
  claims the text itself should be supplying.
- **[BradyStephenson/bible-data](https://github.com/bradystephenson/bible-data)**
  (CC BY 4.0) for bulk parent/child relationship data — see Genealogy /
  Connections Graph above.

---

## Open Questions — Resolved 2026-07-30

All five items flagged during scoping are now resolved; the seed-set build
may proceed.

1. **Era taxonomy**: finalized as drafted — Patriarchal, Exodus/Wilderness,
   Judges, United Monarchy, Divided Monarchy, Exile, Post-Exile/
   Intertestamental, Gospels, Apostolic. **Extended 2026-08-01** with a
   **`Primeval History`** era preceding Patriarchal, for Genesis 1-11 figures
   (Adam through the Table of Nations/Babel) once the timeline began placing
   every person in a genealogical chain, not just full-tier entries — see
   the Timeline section below. This period has no scholarly consensus
   chronology at all, not merely a disputed date the way the Exodus is —
   young-earth, old-earth, and framework readings of Genesis 1-11 disagree
   far more sharply, including on whether the genealogies represent an
   unbroken sequence of years in the first place. The era band is
   deliberately wide and exists only to give these figures *some* ordinal
   position before Patriarchal, never a chronology claim.
2. **Translations**: NASB (default) + KJV for the initial build. NIV/ESV
   deferred, addable later without a schema change.
3. **Genealogy dataset**: [BradyStephenson/bible-data](https://github.com/bradystephenson/bible-data),
   CC BY 4.0. See Genealogy / Connections Graph section for details and the
   pre-import verification step.
4. **Chunking strategy**: one JSON file per person (`data/people/[person_id].json`),
   not sharded batches.
5. **Interpretive-dispute field**: split into `interpretive_dispute` (bool) +
   `interpretive_note` (string), kept fully distinct from Lives of Faith's
   `flagged`/`footnote` moral-concern mechanism, which has no equivalent on
   this site. See the JSON Schema section for the rationale.

---

## What Claude Code Should Do First

1. Read this entire document before doing anything.
2. Confirm understanding of the theological framing differences from Lives
   of Faith (redemptive-historical Christ-thread for OT figures; Scripture's
   own honesty about its heroes' flaws is not something to flag/footnote).
3. The Open Questions above are resolved (2026-07-30) — content generation
   may proceed.
4. Create the directory structure and begin with a small seed set of
   well-documented figures (e.g. Abraham, Moses, David, Ruth, Peter, Paul)
   to prove out the two-tier schema and chunked data architecture before
   scaling toward full coverage.
