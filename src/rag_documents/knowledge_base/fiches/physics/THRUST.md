---
{
  "id": "THRUST",
  "title": "Turbofan thrust and specific fuel consumption — poussée et consommation spécifique",
  "scope": "turbofan",
  "validation_status": "draft",
  "sources": [
    {
      "document": "relation_composants_turboreacteur-10-28.pdf",
      "pdf_page": 1,
      "locator": "§2.1.1–2.1.2"
    },
    {
      "document": "thermodynamic_analysis_turbofan_engine_un.pdf",
      "pdf_page": 1,
      "locator": "Introduction"
    },
    {
      "document": "energy_and_performance_analysis_turbofan.pdf",
      "pdf_page": 5,
      "locator": "§3.8–3.10"
    },
    {
      "reference": "AP3456, Volume 3 — Propulsion, Chapter 1, pp. 3–5."
    },
    {
      "reference": "Étude thermodynamique globale d'un turboréacteur, Chapter II, Section II.2."
    },
    {
      "reference": "Cantwell, B. J. (2024). AA283 — Chapter 5, Section 5.4."
    }
  ]
}
---
# Turbofan thrust and specific fuel consumption — poussée et consommation spécifique

A separate-flow turbofan has cold-stream and hot-stream thrust contributions. Momentum balance includes momentum flux and pressure-area terms at exhaust. The single-inlet single-exhaust equation in NASA §2.1.1 must not be used unchanged for a separate-flow turbofan. SFC is fuel mass flow divided by thrust. The supplied sensor table does not explicitly provide thrust, exhaust areas, exhaust velocities or core and bypass mass flows; direct calculation of total thrust is therefore not established. BPR alone is insufficient.

## Engine efficiency and fuel consumption

Thrust-specific fuel consumption is defined as:

TSFC = mass_flow_fuel/F

The useful propulsive power is:

Power_propulsive = F × V0

The chemical power supplied by the fuel is:

Power_fuel = mass_flow_fuel × LHV

The overall propulsive system efficiency is:

eta_overall = Power_propulsive/Power_fuel

Under consistent definitions:

eta_overall = eta_thermal × eta_propulsive

Thermal efficiency characterizes the conversion of fuel energy into useful mechanical or jet energy.

Propulsive efficiency characterizes the conversion of the available jet energy into useful aircraft propulsive power.

These efficiencies must not be confused with the isentropic efficiencies of individual compressors and turbines.

The standard C-MAPSS sensor set does not directly provide all the thrust, flight velocity and fuel energy information required to calculate these engine-level performance quantities.

## Sources
- relation_composants_turboreacteur-10-28.pdf, page PDF 1, §2.1.1–2.1.2.
- thermodynamic_analysis_turbofan_engine_un.pdf, page PDF 1, Introduction.
- energy_and_performance_analysis_turbofan.pdf, page PDF 5, §3.8–3.10.
- AP3456, Volume 3 — Propulsion, Chapter 1, pp. 3–5.
- Étude thermodynamique globale d'un turboréacteur, Chapter II, Section II.2.
- Cantwell, B. J. (2024). AA283 — Chapter 5, Section 5.4.
