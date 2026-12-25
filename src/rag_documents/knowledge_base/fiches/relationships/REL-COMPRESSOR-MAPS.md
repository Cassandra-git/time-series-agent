---
{
  "id": "REL-COMPRESSOR-MAPS",
  "title": "Compressor operating maps and operating conditions",
  "validation_status": "draft",
  "scope": "turbofan",
  "sources": [
    {
      "reference": "AP3456, Volume 3 — Propulsion, Chapter 6: Compressors, pp. 10–12, Figure 12."
    },
    {
      "reference": "Williams, J. M. (2022). Design of a Efficient Turbofan Engine with Afterburner(s), Chapter 6, compressor maps and off-design analysis."
    },
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.2."
    },
    {
      "reference": "Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, pp. 2–8."
    },
    {
      "reference": "Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.C, Equation 6."
    }
  ]
}
---
# Compressor operating maps and operating conditions

Compressor performance depends on rotational speed, airflow, pressure ratio, inlet thermodynamic conditions and component geometry.

A compressor map represents the relationships between compressor pressure ratio, mass flow rate, rotational speed and efficiency.

Compressor maps commonly contain:

- Constant-speed lines.
- Efficiency contours.
- A surge boundary.
- A high-flow or choking region.
- An operating line.

The operating point results from the matching of the compressor with the other engine components and the control system.

At a given rotational speed, different mass flow rates can correspond to different pressure ratios and efficiencies.

Therefore, rotational speed alone does not uniquely determine compressor outlet pressure or temperature.

Variable stator vanes and compressor bleed valves modify airflow conditions and compressor operating characteristics, particularly during off-design operation.

Nc and NRc provide information about core shaft speed. Nf and NRf provide information about fan or low-pressure shaft speed.

P30 and T30 describe HPC outlet thermodynamic conditions, but they are insufficient to locate an exact HPC operating point without additional information such as inlet pressure, corrected airflow and the appropriate compressor map.

A constant rotational speed does not necessarily imply constant compressor pressure ratio, airflow or efficiency.


## Physical interpretation of compressor speed lines

A compressor speed line represents the possible operating points at a constant corrected rotational speed.

Along a speed line, corrected mass flow, pressure ratio, specific work and efficiency can vary simultaneously.

Two dimensionless parameters used to interpret compressor aerodynamic performance are:

flow_coefficient = V_axial/u

work_coefficient = specific_work/u²

where V_axial is the axial flow velocity and u is the blade circumferential velocity.

The relationship between flow coefficient and work coefficient depends on blade geometry, flow incidence, compressibility and aerodynamic losses.

At low to moderate subsonic flow conditions, the relationship may be approximately linear over a limited operating range.

Near surge or choke, aerodynamic losses and flow limitations modify these relationships.

In some compressor configurations, choking can cause corrected mass flow or specific work to remain approximately constant over a range of pressure ratios.

Therefore, constant corrected speed does not imply constant pressure ratio, temperature rise, efficiency or specific work.

Similarly, an increase in corrected speed does not establish a unique increase in outlet pressure without information about the corresponding operating point.

For the HPC, interpreting relationships between NRc, P30 and T30 requires knowledge of inlet conditions, corrected airflow and compressor performance characteristics.

## Sources
- AP3456, Volume 3 — Propulsion, Chapter 6: Compressors, pp. 10–12, Figure 12.
- Williams, J. M. (2022). Design of a Efficient Turbofan Engine with Afterburner(s), Chapter 6, compressor maps and off-design analysis.
- El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.2.
- Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, pp. 2–8.
- Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.C, Equation 6.
