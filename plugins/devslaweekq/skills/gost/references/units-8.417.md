> **Module of the `gost` skill.** A working interpretation of the standard with traceability to the source clauses; module version 2026-09-16. When to read: read for any work with numbers and units in all document types: unit symbols in upright type, the space between a number and a unit, case-significant prefixes, SI and non-SI units, computer quantities.
>
> **DOCX mechanics.** Values in DOCX: unit symbols are upright type without `w:i`; quantities in text and formulas are italic; a full stop after a symbol is a defect.
>
> **Skill rule above the module.** All mathematics in the document consists of OMML objects (`m:oMath` inline, `m:oMathPara` for display equations); raster, EMF and plain-text typesetting are not accepted. The requirements of the university, department or publisher override the standard; a discrepancy is recorded with both references.

---

# SKILL: GOST 8.417-2024 — units of quantities

SKILL version: 2026-09-16
Normative basis: **GOST 8.417-2024 "GSI. Units of quantities"** (GSI is the State System for Ensuring the Uniformity of Measurements). The standard has been in force since 30.09.2024 and replaces GOST 8.417-2002.

Official card: https://protect.gost.ru/gost/details/fa1165d5-0547-429a-9c3e-f16f4bdb101f


Requirement priority, rule statuses MUST/SHOULD/MAY/LOCAL, the general audit
procedure and the report format are in `SKILL.md`. Layout is in `layout-core.md`; mandatory
elements and volume are in `mandatory-core.md`.

## 1. Critical version rule

For new university works use **GOST 8.417-2024**. The 2002 version has the status "Replaced".

## 2. Purpose

The standard specifies:
- units of quantities;
- their names;
- their symbols;
- definitions;
- rules of application;
- rules of writing.

For a graduation thesis (VKR), an article, a dissertation and a report, this SKILL is needed for numerical values, chart axes, tables, formulas, figure captions and technical specifications.

## 3. International System of Units (SI)

SI base units (international symbol; the standard also gives a national-script symbol where it differs):
- second — s;
- metre — m;
- kilogram — kg;
- ampere — A;
- kelvin — K;
- mole — mol;
- candela — cd.

Within one document, keep a uniform system of symbols, taking into account the language and the local methodological guidelines.

## 4. Derived units

For derived units use the official symbols. Symbols named after scientists use the established letter case.

Examples of unit classes:
- hertz;
- newton;
- pascal;
- joule;
- watt;
- coulomb;
- volt;
- ohm;
- siemens;
- weber;
- tesla;
- henry;
- degree Celsius;
- lumen;
- lux;
- becquerel;
- gray;
- sievert;
- katal.

Check the exact symbol against the tables of the standard.

## 5. Non-SI units

Some non-SI units are permitted for use alongside SI. Before using a specific industry unit, check its status in GOST 8.417-2024 and the requirements of the subject area.

## 6. Prefixes

For decimal multiples and submultiples use the official prefixes and symbols. The case of the symbol matters.

Check especially:
- k — kilo;
- M — mega;
- G — giga;
- m — milli;
- µ — micro;
- n — nano.

Mixing `M` and `m`, `k` and `K` is a substantive error.

## 7. Choice of scale

Choose a multiple or submultiple unit so that the numerical value is convenient to read and compare. In tables and measurement series, one unit for one quantity improves comparability.

## 8. Calculations

To reduce the likelihood of errors, the standard recommends performing intermediate calculations in SI units with prefixes represented as powers of 10, and applying multiple/submultiple units when presenting the result.

## 9. Rules for writing unit symbols

Key requirements of section 8:
- letter symbols of units are set in **upright type**;
- a full stop is not placed after a unit symbol as an abbreviation sign;
- the unit symbol is placed after the numerical value on the same line;
- a space is placed between the number and the letter symbol of the unit;
- for plane angle signs a separate rule applies: a symbol raised above the line is written without such a space;
- the unit is placed after the whole decimal number.

Examples of correct typography:
- `100 kW` (with national symbols: the national abbreviation for kilowatt)
- `80 %`
- `20 °C` (with national symbols the letter C may be written in the national script, per the chosen system of symbols of the standard)
- `423,06 m` (with national symbols: the national symbol for metre; the decimal separator follows the document's language, often a comma)
- `20°` for a plane angle

## 10. Percent

Percent is a separate unit sign for a relative quantity. In text use a space between the number and `%`: `95 %`.

## 11. Temperature

Distinguish kelvin and degree Celsius. Use the symbol and the space per the standard. In formulas and tables keep one system of units or show the conversion explicitly.

## 12. Angle

The signs for degree, minute and second of plane angle are written under a special rule with no space before the raised sign: `20°`.

## 13. Compound units

For products and ratios use standard mathematical notation. Avoid ambiguous chains of slashes. Use parentheses where they are necessary for unambiguity.

## 14. Powers

Exponents of units are formatted as superscripts: m², m³, s⁻¹ (also with national symbols for metre or second). In Word/PDF use a stable mathematical representation.

## 15. Ranges

For ranges of numerical values, place the unit so that it unambiguously refers to the entire range and complies with local formatting rules. For technical texts, forms that exclude reading the unit at only one end of the range are preferred.

## 16. Tables

If all values in a column have one unit, it is rational to state it in the column heading. Repeat the unit in each cell only when methodologically necessary.

## 17. Charts

An axis must have:
- the name of the quantity;
- the symbol of the quantity, if necessary;
- the unit.

Example of the labelling logic: `Time t, s` or the department's format.

## 18. Formulas

In a formula the symbol of a physical quantity and the symbol of a unit are different entities. Quantities are usually typeset in mathematical italic, unit symbols in upright type. Preserve this distinction in Word/LaTeX/Typst.

## 19. Dimension and unit

Do not mix the dimension of a physical quantity, a variable symbol and a unit symbol. When checking formulas, perform dimensional analysis.

## 20. English version of the work

For English text, international unit symbols are preferred. Text in another language may use national or international symbols in accordance with the standard and the rules of the publication. Within one table/formula the system must be consistent.

## 21. Computer quantities

For the amount of information, take into account the annex of the standard and the difference between decimal and binary prefixes. When stating a data volume, explicitly fix the unit and the meaning of the measurement.

## 22. Typical defects

- using GOST 8.417-2002 as current;
- `100kW` without a space (the same in national symbols);
- `80%` without a space;
- a full stop after a unit symbol as after an abbreviation;
- a unit moved to the next line;
- italic for a unit symbol;
- `m` used both as "metre" and "milli" in an ambiguous notation;
- mixing national and international symbols in one table;
- incorrect prefix case;
- missing units on chart axes.

## 23. Machine checklist

- [ ] GOST 8.417-2024 is used.
- [ ] Base units are written correctly.
- [ ] There is a space between the number and the letter unit.
- [ ] Percent is formatted with a space.
- [ ] The angle is formatted with the special sign and no extra space.
- [ ] Unit symbols are set in upright type.
- [ ] There is no abbreviation full stop after a unit.
- [ ] Prefixes have the correct case.
- [ ] Compound units are unambiguous.
- [ ] Tables contain units.
- [ ] Charts contain units on the axes.
- [ ] Formulas have passed dimensional checking.

## 24. SKILL sources

- Rosstandart: https://protect.gost.ru/gost/details/fa1165d5-0547-429a-9c3e-f16f4bdb101f
- Full-text working copy: https://normadocs.ru/gost_8.417-2024
- GARANT: https://base.garant.ru/409276076/
