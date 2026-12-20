# SteelFab Toolkit

**Version 0.1.0 — Excel-based material take-off and fabrication estimating toolkit**

A macro-free workbook for steel estimators, fabrication engineers, quantity surveyors and small workshops. All formulas are editable and documented. This first release uses fictional sample quantities and rates.

## Features

- 100 steel MTO lines with theoretical weight for plates, RHS, CHS, I/H sections, angles and round bars.
- Manufacturer unit-weight and measured surface-area overrides; custom sections with both overrides.
- Painted longitudinal surface area, metric tonnage and input validation.
- Up to 16 coating lines; each has area, DFT, volume solids, transfer loss, pack size and unit price.
- Steel, fabrication, paint, transport, direct cost and contingency estimates.
- Linked summary with missing-input warnings.

## How to use

1. Open `SteelFab_Toolkit.xlsx` in Microsoft Excel and enable automatic calculation. No macros are required.
2. In Summary, change the project and currency.
3. Replace the four fictional entries in Steel MTO. Enter dimensions in mm, lengths in metres and integer quantities. Pale yellow cells are editable.
4. Replace the three example paint coats. A blank area override uses the steel area. A zero override intentionally means no paint for that coat.
5. Enter local rates and transport trips in Cost Estimate. Review the status on Summary. Invalid MTO rows are excluded from totals, so do not use an incomplete estimate.
6. Read the Guide for formulas and assumptions.

## Calculation method

Cross-sectional area in mm² × 0.00785 yields theoretical kg/m for steel density 7,850 kg/m³. Multiply by length and quantity to obtain kg. One metric tonne = 1,000 kg.

Theoretical exposed longitudinal paint area = section perimeter in mm / 1,000 × length × quantity. Plate perimeter = 2(width + thickness); RHS = 2(width + depth); CHS = π × OD; I/H = 4 × flange width + 2 × depth − 2 × web thickness; angle = 2 × (leg1 + leg2); round bar = π × diameter. End faces and internal hollow surfaces are excluded.

Paint litres including transfer loss = area (m²) × dry film thickness (µm) / 1,000 / volume-solids fraction / (1 − loss fraction). Purchased litres are rounded to whole packs per coating line. Use verified manufacturer data and documented loss assumptions.

Cost is an illustrative direct estimate using net theoretical quantities; no stock nesting, VAT, or sales markup is included.

## Reproducible verification

- The separate `formula-map.csv` lists the editable workbook's formulas for review and version control. The workbook itself is the primary source.
- Run `python3 tests/check_release.py` from this directory to inspect saved sample results and compare them with independently calculated expected values. This checks cached release data, not live Excel calculation.
- To test live calculation in Excel, double Steel MTO I8 from 4 to 8. M8 should change from 628 to 1,256 kg; summary steel weight should rise by 628 kg. Restore 4.
- Set Paint MTO G8 to 100%; N8 must flag the invalid input. Restore 20%.
- Clear Steel MTO I8; O8 should flag the missing quantity, and Summary C25 should report Incomplete. Restore 4.
- Set Steel MTO K8 to 0; area should become zero for that line while weight remains unchanged. Restore blank.

## Limitations and responsible use

The workbook estimates quantities and costs, not structural capacity or safety. Geometry assumes sharp corners and uniform sections. It does not account for holes, notches, copes, tapered members, actual stock procurement or supplier-specific section tolerances. Verify manufacturer tables, drawings, coating specifications and local prices before procurement. Use only data you have permission to share publicly.

## Contributing

Open an issue describing the use case, sample inputs, expected result and calculation basis. For a change, include the updated workbook, formula-map diff and a reproducible verification case. The maintainers should review calculations and release notes before accepting changes.

Possible roadmap: supplier profile catalogues with documented permission, plate nesting and scrap allowance, grouping by building or phase, separated paint systems and metric/imperial options.

## License

Released under the MIT license. See LICENSE for details.
