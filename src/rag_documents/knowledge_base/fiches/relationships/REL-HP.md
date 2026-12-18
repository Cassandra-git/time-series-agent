---
{
  "id": "REL-HP",
  "title": "HPC–HPT interaction — high-pressure spool power balance",
  "scope": "turbofan",
  "validation_status": "draft",
  "sources": [
    {
      "document": "energy_and_performance_analysis_turbofan.pdf",
      "pdf_page": 4,
      "locator": "§3.6, Eq. 11"
    },
    {
      "document": "relation_composants_turboreacteur-10-28.pdf",
      "pdf_page": 10,
      "locator": "§3.8"
    },
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "Nc"
    },
    {
      "reference": "Cantwell, B. J. (2024). AA283 — Chapter 5, pp. 21 and 36."
    },
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 4.1.4 and 4.4."
    }
  ]
}
---
# HPC–HPT interaction — high-pressure spool power balance

Documented coupling — Cihangir et al. use a high-pressure spool power balance to calculate turbine outlet conditions in a parametric turbofan cycle (S05, PDF p.4, §3.6, Eq.11). The HPT drives the HPC; the balance includes shaft mechanical efficiency. This is an equilibrium relationship, not a prediction of core speed Nc during a transient. See REL-DYN-TORQUE for the documented transient mechanism.

## Core speed and high-pressure spool dynamics

**Related sensors:** Nc, NRc, T24, T30, P30, Ps30, farB.

The HPT and HPC are mechanically coupled through the high-pressure shaft.

The rotational acceleration of the high-pressure spool depends on the difference between turbine driving torque and compressor resisting torque:

J * d(omega)/dt = torque_HPT - torque_HPC - torque_losses

An increase in Nc indicates a positive net accelerating torque over the corresponding physical time interval.

Changes in core speed influence the compressor operating point and can modify pressure ratio, airflow and temperature rise.

However, compressor pressure and temperature are not determined by rotational speed alone. They also depend on corrected airflow, inlet conditions, component health and engine control.

A correlation between Nc and P30 does not establish a unique causal direction.

## High-pressure shaft energy balance

In a conventional two-spool turbofan, the high-pressure turbine supplies mechanical power to the high-pressure compressor.

Under steady-state operating conditions:

eta_m_HP × Power_HPT = Power_HPC + Power_accessories_HP

For simplified adiabatic component models:

Power_HPC = mass_flow_air × cp_air × (T30 - T24)

Power_HPT = mass_flow_gas × (ht_HPT_in - ht_HPT_out)

An increase in HPC power demand must be matched by the available HPT power during steady operation.

During transient operation, a mismatch between turbine torque and compressor resisting torque changes the rotational speed of the high-pressure shaft.

Nc provides information about the shaft rotational speed but does not directly measure shaft power or torque.

The available temperature measurements do not directly provide the complete HPT enthalpy drop.

## Sources
- energy_and_performance_analysis_turbofan.pdf, page PDF 4, §3.6, Eq. 11.
- relation_composants_turboreacteur-10-28.pdf, page PDF 10, §3.8.
- tableau_sensors_un.pdf, page PDF 1, Nc.
- Cantwell, B. J. (2024). AA283 — Chapter 5, pp. 21 and 36.
- El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 4.1.4 and 4.4.
