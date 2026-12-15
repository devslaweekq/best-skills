> **Module of the `gost` skill.** A working interpretation of the standard with traceability to the source clauses; module version 2026-09-16. When to read: read when preparing the defense of a thesis (VKR) or a research work: structure of the presentation and talk, slides, font sizes, answers to questions. There is no dedicated GOST; the number of slides and the talk duration are set by the university.
>
> **DOCX mechanics.** Not applicable to slides; fallback font sizes: title 28–36 pt, text 20–28 pt, captions not less than 18 pt.
>
> **Skill rule above the module.** All mathematics in the document consists of OMML objects (`m:oMath` inline, `m:oMathPara` for display equations); raster images, EMF and plain-text typesetting do not pass. The requirements of the university, department or editorial office override the standard; a discrepancy is recorded with both references.

---

# SKILL: presentation and talk for the defense of a thesis (VKR) / research work

SKILL version: 2026-09-16

## 1. Document status

There is no separate universal national GOST that defines the structure and design of a thesis presentation for all universities. The requirements for the presentation and the talk are set by the educational organization, the state final assessment (GIA) program, the department and the specific field of study.

This SKILL combines verifiable requirements and stable practices from official university materials. It is used as a fallback when the local methodological guide leaves some parameters open.

## 2. Priority of requirements

1. The GIA program of the specific educational program.
2. The university regulation on the thesis/defense.
3. The department's methodological guidelines.
4. The approved presentation template.
5. This SKILL.

The number of slides, the talk duration, the template and the mandatory blocks are always to be treated as LOCAL parameters.

## 3. Verified university benchmarks

Official sources show differing local norms:
- HSE University (NRU HSE) in one of its programs sets 7–8 slides and requires the goal, tasks, object/subject, methods/models, results and conclusions to be shown;
- individual HSE programs set 6–10 minutes for a concept presentation and forbid reading the speech text aloud;
- Moscow State University (MSU) in a number of departments singles out relevance, object, subject, goal, tasks and novelty as mandatory elements of the presentation;
- methodological materials hosted on the domain of Bauman Moscow State Technical University contain an example of a local requirement: 12–15 slides, numbering, a minimum font size of 15 pt, a light background and mandatory units of measurement for quantitative data;
- Peter the Great St. Petersburg Polytechnic University (SPbPU) states directly that the requirements for the presentation are set by the specific educational program.

Consequence for the agent: the local norm determines the parameters; the universal template sets only the logic of an evidence-based narrative.

## 4. Purpose of the defense

The presentation must allow the committee to quickly verify:
- what problem the work solves;
- how the goal is formulated;
- what the author did;
- by what methods;
- what results were obtained;
- what confirms them;
- what the novelty/practical significance is;
- where the limits of applicability lie;
- how the results relate to the conclusions of the thesis.

## 5. Basic structure of a research defense

In the absence of a rigid local template, use the following sequence:

1. Title slide.
2. Problem and relevance.
3. Object, subject, goal and tasks.
4. Scientific novelty / key idea.
5. Method / mathematical model / algorithm.
6. Datasets or experimental protocol.
7. Key result No. 1.
8. Key result No. 2.
9. Comparison with baseline methods / the initial state.
10. Practical significance / software implementation.
11. Limitations and limits of applicability.
12. Final conclusions / propositions confirmed by the experiment.

Adapt the number of slides to the regulation. With 7–8 slides, merge related blocks. With 12–15 slides, separate methods and results.

## 6. Structure of a technical/software thesis

Recommended evidence line:
1. the task;
2. requirements;
3. initial state/problem;
4. solution architecture;
5. algorithm;
6. implementation;
7. test protocol;
8. results;
9. comparison;
10. limitations;
11. effect of deployment/application;
12. conclusions.

Code on a slide is used only as a short fragment necessary to explain the algorithmic solution. The main proof is built through a diagram, a formula, an experiment and a result.

## 7. Structure of a dissertation-type presentation

For a high-level research work:
1. relevance and problem;
2. goal;
3. tasks;
4. object and subject;
5. scientific novelty;
6. propositions/results submitted for defense;
7. mathematical models;
8. numerical methods;
9. software package;
10. protocol of the computational experiment;
11. main results for each proposition;
12. comparisons;
13. practical significance;
14. limitations;
15. publications/approbation if necessary;
16. final conclusions.

## 8. Title slide

Minimum content, if the local template does not set more:
- name of the organization/department if necessary;
- topic of the work;
- full name of the author;
- program/group if required;
- full name and status of the supervisor;
- city;
- year.

The topic must match the approved wording word for word.

## 9. Relevance

Relevance is shown through a concrete deficit:
- an unsolved scientific problem;
- a limitation of existing methods;
- a practical need;
- a measurable defect;
- a contradiction between the requirements and the existing state.

Avoid general formulas such as "the topic is relevant in the modern world".

## 10. Goal and tasks

The goal is one final scientific/engineering result. The tasks are the stages that have actually been completed and have a result in the work.

On the final slide the conclusions must mirror these tasks.

## 11. Scientific novelty

State the object of novelty explicitly:
- a new model;
- a new numerical method;
- a new criterion;
- a new procedure;
- a new algorithm;
- a new software implementation as a software package;
- a new confirmed experimental effect.

Each novelty item must have a slide with evidential support.

## 12. Method

Show the method as a short chain:
`Input → transformation → criterion/algorithm → output → verification`.

For a complex algorithm, use a diagram, pseudocode or a formula. Large code listings are moved to backup slides.

## 13. Experimental protocol

The committee must see:
- the data;
- the split;
- the baseline methods;
- the parameters;
- the metrics;
- the number of repetitions/seeds, if any;
- the computing environment, when it affects the conclusion;
- the success criterion.

## 14. Results

Each main results slide is built by the formula:
**claim in the title → chart/table/diagram → one short explanation**.

The title must state the result, for example: `Coarsening to the last admissible state reduces the representation size by a factor of 4.1`.

## 15. Charts

A chart must have:
- clear axes;
- units;
- a legend if necessary;
- sufficiently large labels;
- visual emphasis of the compared result;
- a data source caption for external data.

In a presentation, one main chart per slide is preferable.

## 16. Tables

Tables suit a small number of comparable values. Convert large experimental tables into a heatmap, a chart or an abridged table with key rows. The full table remains in the thesis or on a backup slide.

## 17. Formulas

Leave on the slide only the formulas needed to understand the method or the conclusion. After a formula, give an explanation of the symbols in abbreviated form. A tiny formula of dozens of elements reduces the verifiability of the presentation.

## 18. Text on the slide

The text must support the oral talk. Use:
- short theses;
- nouns and action verbs;
- numbers;
- conclusions;
- captions for visualizations.

Move long paragraphs to the speech text or the work itself.

## 19. Font size

If a local minimum exists, apply it. Universal fallback for the audience:
- title usually 28–36 pt and above;
- body text usually 20–28 pt;
- chart captions usually 18 pt and above.

These are editorial recommendations, not a GOST. If a slide requires a smaller font size, its content should be shortened or moved to backup.

## 20. Contrast and background

High contrast is mandatory for legibility. Local guides often recommend dark text on a light background. The reverse is acceptable with a good projector and a stable template.

## 21. Color

Color is used functionally:
- one color for the main method;
- one for the baseline method;
- one for warnings/limitations.

Do not encode classes only by hues that are hard to tell apart. The palette must be robust to the projector and to color vision deficiencies.

## 22. Slide numbering

If the local guide requires numbering, the title slide usually stays without a visible number and the others are numbered. In the absence of a requirement, numbering is useful for the committee's questions: `go back to slide 8`.

## 23. Units of measurement

Any quantitative data must have units wherever the quantity has a dimension. Apply GOST 8.417-2024.

## 24. References and sources on slides

For external data, images and borrowed charts, give a short source on the slide and the full record in the work/backup. For the author's own results a source is not required, but the dataset name and the protocol must be clear.

## 25. The talk

The talk is built in sync with the slides. Recommended time principle:
- 10–15 % — problem and goal;
- 20–30 % — method;
- 45–55 % — results;
- 10–15 % — conclusions.

The specific timing is determined by the defense regulation.

## 26. Reading the text

Official university rules in a number of programs directly require a free-form talk and restrict reading from the slides/notes. Prepare an oral script and rehearse it from the key theses.

## 27. Answers to questions

Create backup slides for expected questions:
- detailed parameters;
- additional datasets;
- full tables;
- ablation;
- limitations;
- program architecture;
- examples of errors;
- formal proofs;
- list of publications.

Backup slides are placed after the final slide and are not included in the main timing.

## 28. Final slide

The final slide must stay on the screen during the questions and contain the main results/propositions. A slide with only the words "Thank you for your attention" wastes useful area.

## 29. Technical readiness

Before the defense, prepare:
- PPTX;
- a PDF copy;
- a local copy with no internet dependencies;
- fonts/videos embedded or replaced with safe formats;
- a spare flash drive for an in-person defense;
- a backup way to open the file;
- a version tested on the audience computer, if access is available.

## 30. Video and animations

Include video only when it has direct evidential value. Check the local time regulation. Use animations for the sequential reveal of a complex diagram, avoiding decorative effects.

## 31. Online defense

For a remote defense, additionally check:
- screen resolution;
- access to window sharing;
- font stability;
- legibility at 720p/1080p;
- microphone;
- camera;
- backup PDF;
- uploading the presentation to the LMS by the set deadline.

## 32. Link between the presentation and the thesis

Every significant claim of the presentation must have a basis in the thesis. New experimental results that appear only on slides should be included in the text of the work before final submission, or explicitly presented as an additional demonstration if the regulation allows.

## 33. Content checklist

- [ ] The topic matches the order/approval.
- [ ] Relevance is concrete.
- [ ] There is one goal and it is verifiable.
- [ ] The tasks are completed.
- [ ] Object/subject are present, if required.
- [ ] Novelty is formulated.
- [ ] The method is shown.
- [ ] The experiment is reproducible by its key parameters.
- [ ] There are baseline methods.
- [ ] The main results are confirmed quantitatively.
- [ ] Limitations are stated.
- [ ] The conclusions answer the tasks.

## 34. Formatting checklist

- [ ] The local template is applied.
- [ ] The number of slides matches the regulation.
- [ ] Slides are numbered, if required.
- [ ] The font is legible from the back row.
- [ ] There are no long paragraphs on the slides.
- [ ] Charts have axes and units.
- [ ] Tables are legible.
- [ ] The color scheme is uniform.
- [ ] Sources of external materials are given.
- [ ] The PDF version matches the PPTX.

## 35. Defense checklist

- [ ] The talk fits the regulation in three consecutive rehearsals.
- [ ] The talk is delivered freely.
- [ ] Transitions between slides are rehearsed.
- [ ] Answers to 10–20 expected questions are prepared.
- [ ] Backup slides are ready.
- [ ] The demonstration is tested on the target computer/projector.
- [ ] The file is uploaded to the LMS on time.

## 36. SKILL sources

- HSE University, requirements for a thesis presentation (example of 7–8 slides): https://www.hse.ru/data/2020/12/11/1356559876/PRAVILA_VKR_IPPS_2020.pdf
- HSE University, GIA 2026: https://pravo.hse.ru/doplaw/assessment
- HSE University, requirements for the oral presentation of a concept: https://economics.hse.ru/support/project_Proposal
- SPbPU, 2025 methodological recommendations with a separate section on the talk and presentation: https://elib.spbstu.ru/dl/5/tr/2025/tr25-41.pdf/info
- SPbPU: the requirements for the presentation are set by the educational program: https://immit.spbstu.ru/info/119/
- MSU, example of the defense procedure and presentation: https://genhist.philol.msu.ru/trebovaniya-k-napisaniyu-i-zashhite-vkr/
- MSU Institute of Asian and African Studies, elements of the presentation: https://iaas.msu.ru/spravochnik/trebovaniya-k-rabotam-i-dissertacziyam/
- Methodological guide on the thesis hosted on the domain of Bauman Moscow State Technical University, local parameters of the presentation: https://mf.bmstu.ru/assets/info/faculty/lt/caf/lt6/lit/litcaf/docs/metod_vkr.pdf
- Ural Federal University (UrFU), requirements for the thesis and the graphic material/presentation: https://nti.urfu.ru/data/pages/27/vkr.pdf

Before use, look for the current document of your own educational program: the requirements of different universities, and even of different programs of the same university, differ substantially.
