# Research: Make Fun image entry

## 1. Requirements and acceptance gate

This submission is a single still image for the Make Fun competition. The specified subject is a cat sitting on a computer keyboard while it is caught in the act, wearing an innocent expression that denies what has just happened. One paw remains visibly planted on the keys, while the other paw is raised in a comic gesture of denial. The monitor behind the cat shows only abstract gibberish: rows of short dark bars and dots of varying lengths, plus one conspicuously orange horizontal bar. No readable words, letters, labels, captions, signs, or other text may appear inside the picture. The image must communicate this one-frame joke at thumbnail size and must not be split into panels or include a separate text block.

The delivery gate is exact. The renderer is `main.py`, written in Python using only standard-library modules (`struct`, `zlib`, `math`, and `os`). It must run in under ten seconds, be deterministic, and create the output directory if necessary. It must write a PNG named `entry.png` at exactly 1024 by 1024 pixels. The output must be smaller than 1 MiB, and `MAKEFUN_OUTPUT_DIR` must be honored when present, with `/output` as the fallback. No Pillow, no network access, no randomness, and no time-dependent behavior are permitted.

The visual acceptance gate is equally important. The cat must be large and close to the viewer, with an innocent, symmetrical face and clear eyes directed at the viewer. Its raised paw must be connected to the body and serve as the denial gesture. Its other paw must connect to the body and remain planted on the keyboard. A bright orange key must be immediately to the right of the planted paw, slightly lower than adjacent keys, with a toe touching the key's left edge so that the action reads as a press. Two cream keys must pop above the keyboard's top edge near the planted paw, visibly tilted and separated from the regular grid. These details make the keyboard action legible even before fine details are seen.

The requested entry slug is `u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7`. The competition is already open, entry is free, and the stated closing time is 2026-12-20T17:50Z. The intended submission is one image only: the subject, action, reaction, and visual twist all have to survive in one frame without explanatory prose.

## 2. Rank and field analysis

The field is reported as 7,139 rivals. The judge uses pairwise comparison, and the images are withheld during judging, so the available field signal is titles rather than the competing artwork. The cited title sample contains 615 titles, with the terms "paw" appearing 146 times, "deny" 144 times, "sent" 79 times, "keys" 75 times, "who" 47 times, "caught" 40 times, "gibberish" 39 times, "enter" 35 times, "boss" 27 times, and "halo" 22 times. These counts are useful but must not be mistaken for a complete census of all 7,139 entrants. They are a sampled title distribution and should guide differentiation without claiming certainty about the unseen images.

The strongest saturation risk is in the phrase family around "sent," "enter," and a boss receiving an email. "Halo" is also saturated. Those are common office-email concepts and, for this scene, risk turning a physical cat comedy beat into a generic message-received gag. The image should show what the cat typed through body language and abstract screen marks rather than relying on semantic text. "Paw," "deny," "caught," "keys," and "gibberish" are directly relevant, but they are also common enough that a literal title alone cannot differentiate the work.

The likely winning pattern inferred from the judge brief is immediate visual causality: one frame must land in a glance; the cat's expression and reaction should be unmistakable; the close-up action should remain legible; and the humor must come from a twist between the innocent reaction and the incriminating paw. This means the composition should not require the monitor's abstract marks to be decoded. The monitor only needs to establish that the cat has typed something, while the raised paw and planted guilty paw carry the joke. A single bright orange key provides a second, very small-scale focal accent, and the two flying keys provide evidence of the recent key action.

The saturation check is therefore explicit: do not depict an email inbox, a sent-mail notification, a boss-facing message, a halo, readable lettering, or a multi-panel before-and-after. Do not make the cat merely look guilty or merely look surprised. Show denial through the raised paw and wide innocent eyes while preserving the physical contradiction of the other paw pressing an orange key. Avoid a busy desk full of props. The screen's bars are allowed only as abstract shapes, not as words. The background is a plain dark teal wash, and the subject occupies most of the frame. These choices provide a distinct visual joke while reducing competition with familiar email and title tropes.

## 3. Competition rules and round structure

The stated process includes a force-last rule, a quota of five entries per day, blind rounds, Swiss-stage rounds followed by playoffs, and a final heat that starts from zero. Force-last means a submission can be placed into the final-last position when required by the competition mechanics, so reliability and timely entry matter even when judging confidence is high. The daily quota of five limits how many opportunities are available; each entry therefore needs a deliberate subject and an independently checkable output rather than a near-duplicate variation.

Blind judging means entrants cannot rely on rivals' images, reactions, or audience votes to shape the immediate submission. The reviewer sees a competing image beside the entry and makes a relative judgment. The blind condition reinforces the need for an image that explains itself without a caption: the viewer must understand who is on the keyboard, which paw is still involved, and why the raised paw feels comically innocent.

Swiss and playoff rounds introduce progressive comparison. A strong entry must not merely survive an early pairing; it needs a defensible advantage under the ordered criteria. The final heat is explicitly described as starting from zero, so prior rank or momentum cannot be assumed to carry over. The practical strategy is to optimize the one-frame visual story rather than to preserve the assumptions of an earlier round.

No submission action is part of this task. The local work is limited to producing the compliant renderer and metadata files, verifying the deterministic PNG, and making the requested targeted visual correction. The deadline, free-entry status, and open competition are context for prioritization, not instructions to bypass the local validation gate.

## 4. Judge criteria, in order

The judge criteria are quoted here in their stated order:

1. "one-frame story lands in a glance (on-subject)"
2. "cat expression/reaction"
3. "legible close-up action"
4. "humour of twist"

Criterion 1 asks whether the entire story can be understood in a glance and whether the subject is unmistakably a cat on a keyboard. Criterion 2 asks whether the reaction is expressive and whether the viewer can read the cat's emotion. Criterion 3 asks whether the important physical action is legible in a close-up composition. Criterion 4 asks whether the mismatch between the cat's innocent pose and its exposed action produces a twist that is funny.

The first two criteria are prioritized over the other two when candidates are considered. A technically attractive illustration that lacks a clear cat reaction or a readable action is weaker than a simpler one with immediate facial and bodily storytelling. The final criterion follows naturally when the first three are strong: the comedy comes from denying the obvious while visibly committing the act.

## 5. Candidate concepts, scoring, and selected direction

### Candidate A — "email delivered to the boss"

This concept places the cat at a keyboard with the raised paw apparently sending a message to a boss. Its visual anchor would be the monitor and an abstract orange notification, but the humor is mostly semantic and depends on the viewer interpreting office-email conventions. It also directly overlaps the saturated title family around "sent," "enter," and "boss email." Editorial risk is **veto**: readable lettering is prohibited, abstract bars cannot carry a boss-email joke without captions, and the scene drifts toward the most crowded part of the field. Criterion 1 score: 2/5. Criterion 2 score: 3/5. Criterion 3 score: 2/5. Criterion 4 score: 2/5.

### Candidate B — "cat caught with one paw in the cookie jar"

The cat sits behind a keyboard while reaching toward a jar, combining a guilty paw with an innocent expression. The twist is instantly familiar, but it changes the requested subject and makes the keyboard secondary rather than the site of the action. Editorial risk is **veto** because the brief specifically requires the planted paw to be pressing keys and the monitor to carry just-typed gibberish. A cookie or jar also adds narrative clutter and weakens the close-up keyboard beat. Criterion 1 score: 3/5 for clarity, but only 2/5 for on-subject fidelity. Criterion 2 score: 3/5. Criterion 3 score: 3/5. Criterion 4 score: 3/5, though the joke is less fresh than the requested act.

### Candidate C — "split confession, one paw up and one paw down"

The cat sits directly on the keyboard with both paws conspicuously visible: one raised beside its face in theatrical denial and the other planted on an orange key. Two keys pop upward near the planted paw, showing the fresh disturbance, while the monitor behind contains only abstract bars. This gives the judging criteria a physical chain: guilty action below, innocent face above, contradictory raised paw beside the face, and abstract typing evidence behind. Criterion 1 score: 5/5 because the whole premise is visible immediately. Criterion 2 score: 5/5 because the wide eyes, raised brows, tiny mouth, and raised paw combine into an unmistakable innocent denial. Criterion 3 score: 5/5 because the orange pressed key, toe contact, planted paw, and popped keys form a readable close-up action. Criterion 4 score: 5/5 because the comedy is the direct contradiction between denial and continued pressing.

Candidate C is selected because it follows the supplied brief exactly, resolves the targeted defects in the existing render, and differentiates itself from the saturated email-title cluster. Its visual risks are **revise**, not veto. The main risk is making the orange key blend into the keyboard, so it must be intensely bright, immediately adjacent to the planted paw, and slightly lower than neighboring keys. A second risk is making the popped keys disappear into the dark background, so both must be cream, outlined, tilted, and placed above the keyboard's top edge close to the paw. A third risk is allowing the raised paw to look detached, so the arm must remain a continuous thick shape from shoulder to paw. The monitor must remain abstract so there is no lettering violation. The chosen scene text should explicitly preserve both the glance-level story and the physical evidence in the README.

3-word angle: innocent keyboard denial
Criterion 1: one-frame story lands in a glance -> one-frame denial story lands at a glance
Criterion 2: cat expression/reaction -> innocent eyes sell the cat's denial