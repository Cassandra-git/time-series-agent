---
{
  "scope": "turbofan",
  "validation_status": "draft",
  "id": "EQ-TURB",
  "title": "Turbine expansion, work and efficiency",
  "sources": [
    {
      "document": "energy_and_performance_analysis_turbofan.pdf",
      "pdf_page": 4,
      "locator": "§3.6–3.7, Eq. 14"
    },
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.1.4, PDF pp. 45–46."
    },
    {
      "reference": "Étude thermodynamique globale d'un turboréacteur, Chapter II, Section II.3."
    },
    {
      "reference": "AP3456, Volume 3 — Propulsion, Chapter 8: Turbines."
    }
  ]
}
---
# Turbine expansion, work and efficiency

A gas turbine extracts mechanical work from a high-temperature gas stream through expansion.

For a steady, adiabatic, uncooled turbine:

w_t = ht_in - ht_out

Using constant specific heat:

w_t = cp_gas × (Tt_in - Tt_out)

The power extracted from the gas stream is:

Power_t = mass_flow_gas × w_t

For isentropic expansion of a calorically perfect gas:

Tt_out_s/Tt_in = (Pt_out/Pt_in)^((gamma - 1)/gamma)

The turbine isentropic efficiency is:

eta_t = (Tt_in - Tt_out)/(Tt_in - Tt_out_s)

The actual outlet total temperature is therefore:

Tt_out = Tt_in × [1 - eta_t × (1 - (Pt_out/Pt_in)^((gamma - 1)/gamma))]

At fixed turbine inlet temperature and pressure ratio, decreasing turbine efficiency reduces the extracted specific work and increases the outlet total temperature.

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

T50 measures the LPT outlet total temperature.

T50 alone cannot determine turbine work or turbine efficiency because the corresponding turbine inlet temperature and pressure ratio are required.

Cooling flows such as W31 and W32 introduce additional mass and enthalpy terms, limiting the direct applicability of the uncooled turbine model.

## Polytropic efficiency

Turbine polytropic efficiency compares actual differential work extracted with ideal differential work for a specified pressure change. It differs from finite-stage isentropic efficiency. Separate cold and hot gas properties may be needed (Cihangir et al., Eq. 14).

## Sources
- energy_and_performance_analysis_turbofan.pdf, page PDF 4, §3.6–3.7, Eq. 14.
- El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.1.4, PDF pp. 45–46.
- Étude thermodynamique globale d'un turboréacteur, Chapter II, Section II.3.
- AP3456, Volume 3 — Propulsion, Chapter 8: Turbines.
