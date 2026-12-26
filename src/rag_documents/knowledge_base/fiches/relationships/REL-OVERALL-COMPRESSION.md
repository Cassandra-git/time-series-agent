---
{
  "id": "REL-OVERALL-COMPRESSION",
  "title": "Low-pressure and overall core compression",
  "scope": "turbofan",
  "validation_status": "draft",
  "sources": [
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 4.1.2 and 4.4, PDF pp. 41–43 and 55–56."
    },
    {
      "reference": "Cantwell, B. J. (2024). AA283 — Chapter 5, pp. 19–21 and 34–36."
    },
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.4, PDF pp. 55–56."
    },
    {
      "reference": "AP3456, Volume 3 — Propulsion, Chapter 6: Compressors, pp. 8–9."
    },
    {
      "reference": "Cantwell, B. J. (2024). AA283 — Chapter 5, pp. 16–18 and 32–33."
    }
  ]
}
---
# Low-pressure and overall core compression

The overall core compression process includes the successive compression processes occurring between the fan inlet and the high-pressure compressor outlet.

The cumulative total temperature ratio can be decomposed into individual compression temperature ratios:

T30/T2 = (T24/T2) × (T30/T24)

The cumulative temperature increase can also be decomposed:

T30 - T2 = (T24 - T2) + (T30 - T24)

For approximately adiabatic compression and constant specific heat, the overall specific enthalpy increase is:

delta_h_core = cp × (T30 - T2)

The high-pressure compression contribution is:

delta_h_HPC = cp × (T30 - T24)

The low-pressure core compression contribution is:

delta_h_LP = cp × (T24 - T2)

For successive compatible total pressure stations, the overall pressure ratio is the product of the individual component pressure ratios.

If P2 is confirmed to represent the total pressure at the fan inlet, P30/P2 can be used as an overall core compression pressure ratio between these measurement stations.

It must not be interpreted as the isolated HPC pressure ratio.

A constant T2 does not require T30 to remain constant. T30 also depends on the temperature rise produced by the successive compression stages, their pressure ratios and their efficiencies.

These relationships describe the thermodynamic state changes along the core flow path. They do not directly determine the cause of temporal variations.

## Low-pressure core and bypass paths

The fan processes core and bypass air; LPC further compresses core air. T24 - T2 includes fan core compression and is not the LPC rise alone. P15 is bypass duct total pressure, not LPC outlet pressure. T24/T2 and P15/P2 need not describe the same process and cannot generally yield exact efficiency. At comparable ratios and efficiencies, warmer inlet air raises downstream temperature. Ambient conditions affect corrected speed and operating points. See EQ-COMP and EQ-COMP-WORK.

## Sources
- El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 4.1.2 and 4.4, PDF pp. 41–43 and 55–56.
- Cantwell, B. J. (2024). AA283 — Chapter 5, pp. 19–21 and 34–36.
- El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.4, PDF pp. 55–56.
- AP3456, Volume 3 — Propulsion, Chapter 6: Compressors, pp. 8–9.
- Cantwell, B. J. (2024). AA283 — Chapter 5, pp. 16–18 and 32–33.
