---
{
  "id": "EQ-TOTAL",
  "title": "Total and static pressure and temperature — grandeurs totales et statiques",
  "scope": "general compressible flow; applicable under assumptions",
  "validation_status": "draft",
  "sources": [
    {
      "document": "relation_composants_turboreacteur-10-28.pdf",
      "pdf_page": 1,
      "locator": "§2.2 total temperature"
    },
    {
      "document": "relation_composants_turboreacteur-10-28.pdf",
      "pdf_page": 2,
      "locator": "§2.2 total pressure"
    },
    {
      "reference": "Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, Compressor Map Basics, pp. 2–3."
    },
    {
      "reference": "Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, nozzle modeling."
    }
  ]
}
---
# Total and static pressure and temperature — grandeurs totales et statiques

For steady compressible flow of a calorically perfect gas, $T_t=T+V^2/(2c_p)=T[1+(\gamma-1)M^2/2]$. Total pressure is defined by reversible adiabatic deceleration: $P_t/P=[1+(\gamma-1)M^2/2]^{\gamma/(\gamma-1)}$. T is static absolute temperature, V velocity (m/s), cp specific heat (J/kg/K), M Mach number, gamma specific heat ratio. P and Pt are absolute pressures. These are local stagnation relations, not a pressure-loss model across a compressor.


## Mach number and total-to-static pressure relationship

**Related sensors:** P30, Ps30, T30.

The Mach number is the ratio of local fluid velocity to local speed of sound:

M = V / sqrt(gamma * R * T_static)

For a calorically perfect gas, the relationship between total and static pressure is:

P_total / P_static = (1 + (gamma - 1) / 2 * M²)^(gamma / (gamma - 1))

P30 and Ps30 represent total and static pressure at the HPC outlet. Their ratio depends on the local Mach number.

An increasing P30/Ps30 ratio may indicate an increasing local Mach number, assuming compatible pressure measurements and approximately constant gas properties.

A difference between P30 and Ps30 trends does not necessarily indicate a pressure sensor fault.

The local Mach number at the HPC outlet must not be confused with aircraft flight Mach number.

## Compressible mass flow and choking

For a calorically perfect gas undergoing isentropic flow, the mass flow rate through a cross-sectional area can be expressed using total pressure, total temperature and local Mach number:

mass_flow = A × Pt/sqrt(Tt) × sqrt(gamma/R) × M × [1 + (gamma - 1)/2 × M²]^(-(gamma + 1)/(2 × (gamma - 1)))

The corresponding flow parameter is:

mass_flow × sqrt(Tt)/Pt

For a fixed flow area and gas properties, this parameter depends on Mach number.

The mass flow parameter reaches its maximum at Mach 1.

When a limiting flow section becomes choked, further reduction in downstream pressure does not necessarily increase mass flow if upstream total conditions remain fixed.

This relationship explains why compressor and turbine performance maps may contain regions where corrected mass flow changes only slightly despite variations in pressure ratio.

Absolute mass flow cannot be calculated from total pressure and total temperature alone without the corresponding flow area and Mach number or equivalent information.

## Sources
- relation_composants_turboreacteur-10-28.pdf, page PDF 1, §2.2 total temperature.
- relation_composants_turboreacteur-10-28.pdf, page PDF 2, §2.2 total pressure.
- Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, Compressor Map Basics, pp. 2–3.
- Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, nozzle modeling.
