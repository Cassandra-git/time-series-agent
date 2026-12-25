---
{
  "scope": "turbofan",
  "validation_status": "draft",
  "id": "EQ-COMP",
  "title": "Compressor pressure, temperature and isentropic efficiency",
  "sources": [
    {
      "document": "energy_and_performance_analysis_turbofan.pdf",
      "pdf_page": 4,
      "locator": "Eq. (3)–(5)"
    },
    {
      "document": "relation_composants_turboreacteur-10-28.pdf",
      "pdf_page": 2,
      "locator": "§2.2"
    },
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "T24,T30,P30,Ps30"
    },
    {
      "document": "energy_and_performance_analysis_turbofan.pdf",
      "pdf_page": 4,
      "locator": "Eq. 4"
    },
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.1.2, PDF pp. 41–43."
    },
    {
      "reference": "Étude thermodynamique globale d'un turboréacteur, Chapter II, Section II.3."
    },
    {
      "reference": "Cantwell, B. J. (2024). AA283 — Chapter 5, non-ideal turbofan cycle, pp. 32–36."
    }
  ]
}
---
# Compressor pressure, temperature and isentropic efficiency

Compression increases the total pressure and total enthalpy of the working fluid through mechanical work input.

For an isentropic compression of a calorically perfect gas:

Tt_out_s/Tt_in = (Pt_out/Pt_in)^((gamma - 1)/gamma)

The actual compressor isentropic efficiency is:

eta_c = (Tt_out_s - Tt_in)/(Tt_out - Tt_in)

Combining these equations gives:

Tt_out = Tt_in × [1 + (pi_c^((gamma - 1)/gamma) - 1)/eta_c]

where pi_c = Pt_out/Pt_in.

At constant inlet temperature and efficiency, increasing the compressor pressure ratio increases its outlet total temperature.

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

## Sources
- energy_and_performance_analysis_turbofan.pdf, page PDF 4, Eq. (3)–(5).
- relation_composants_turboreacteur-10-28.pdf, page PDF 2, §2.2.
- El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.1.2, PDF pp. 41–43.
- Étude thermodynamique globale d'un turboréacteur, Chapter II, Section II.3.
- Cantwell, B. J. (2024). AA283 — Chapter 5, non-ideal turbofan cycle, pp. 32–36.
- tableau_sensors_un.pdf, page PDF 1, T24,T30,P30,Ps30.
- energy_and_performance_analysis_turbofan.pdf, page PDF 4, Eq. 4.
