---
{
  "id": "REL-P30-PS30",
  "title": "P30 and Ps30 — HPC outlet total/static pressure",
  "scope": "turbofan",
  "validation_status": "draft",
  "sources": [
    {
      "document": "relation_composants_turboreacteur-10-28.pdf",
      "pdf_page": 2,
      "locator": "§2.2"
    },
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "P30, Ps30"
    },
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 1.1, 1.3 and 1.5."
    }
  ]
}
---
# P30 and Ps30 — HPC outlet total/static pressure

Physical principle and sensor mapping — P30 is HPC outlet total pressure and Ps30 is HPC outlet static pressure in the supplied table (S12, p.1). NASA S10 §2.2 defines total pressure through reversible adiabatic deceleration and relates it to static pressure and Mach number for a perfect gas. Application to these two variables requires a common flow state and compatible absolute pressure units. Neither the source nor the sensor table establishes a specific fault signature or mass-flow change. See EQ-TOTAL for the source equation.


## Joint interpretation of HPC outlet pressures

**Related sensors:** P30, Ps30, T30.

P30 and Ps30 describe different pressure quantities at the HPC outlet.

P30 includes the effect of fluid motion through the stagnation pressure definition, whereas Ps30 represents local static pressure.

Under compatible flow conditions, the ratio P30/Ps30 is related to the local Mach number.

If both pressures increase proportionally, their ratio remains constant, which is consistent with approximately constant local Mach number under constant gas properties.

If P30 increases faster than Ps30 in relative terms, their ratio increases.

Changes in this pressure ratio may reflect changes in local flow conditions. They do not independently establish changes in mass flow rate, compressor efficiency or component health.
## Local Mach number and thermodynamic state

If P30 and Ps30 represent compatible total and static pressures at the same HPC outlet station, their ratio can be related to the local Mach number.

For a calorically perfect gas:

M = sqrt[2/(gamma - 1) × ((P30/Ps30)^((gamma - 1)/gamma) - 1)]

If T30 represents the corresponding local total temperature, the static temperature can be estimated as:

T_static = T30/[1 + (gamma - 1)/2 × M²]

The local flow velocity is:

V = M × sqrt(gamma × R × T_static)

The local gas density can be estimated using:

rho = Ps30/(R × T_static)

All pressures and temperatures must be expressed in compatible absolute units.

These equations require consistent measurement stations and appropriate gas properties.

The resulting Mach number describes the local compressor outlet flow, not the aircraft flight Mach number.

The physical plausibility of the calculated state must be verified before interpreting the result. Inconsistent pressure conventions or measurement locations invalidate the direct application of these equations.

## Sources
- relation_composants_turboreacteur-10-28.pdf, page PDF 2, §2.2.
- tableau_sensors_un.pdf, page PDF 1, P30, Ps30.
- El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 1.1, 1.3 and 1.5.
