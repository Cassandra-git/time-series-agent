---
{
  "scope": "turbofan",
  "validation_status": "draft",
  "id": "REL-LP",
  "title": "Low-pressure spool power balance and T24–T50 coupling",
  "sources": [
    {
      "document": "relation_composants_turboreacteur-10-28.pdf",
      "pdf_page": 10,
      "locator": "Eq. 3.23–3.30"
    },
    {
      "document": "energy_and_performance_analysis_turbofan.pdf",
      "pdf_page": 4,
      "locator": "§3.6"
    },
    {
      "reference": "Cantwell, B. J. (2024). AA283 — Chapter 5, turbine-compressor-fan matching."
    },
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.4."
    },
    {
      "reference": "Cantwell, B. J. (2024). AA283 — Chapter 5, turbine-compressor-fan matching, pp. 21 and 36."
    },
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.4, PDF pp. 55–56."
    },
    {
      "reference": "AP3456, Volume 3 — Propulsion, Chapters 6 and 8."
    }
  ]
}
---
# Low-pressure spool power balance and T24–T50 coupling

In a conventional direct-drive two-spool turbofan, the low-pressure turbine supplies mechanical power to the fan and low-pressure compressor through the low-pressure shaft.

T24 represents the LPC outlet total temperature, while T50 represents the LPT outlet total temperature.

The steady-state low-pressure shaft power balance can be expressed as:

eta_m × Power_LPT = Power_fan + Power_LPC + Power_accessories

where eta_m represents the mechanical transmission efficiency.

The low-pressure turbine power is approximately:

Power_LPT = mass_flow_gas × (ht_LPT_in - ht50)

The fan power depends on the airflow processed by the fan and its specific enthalpy increase.

The LPC power depends on the core airflow and its specific enthalpy increase.

The fan processes both core and bypass airflow. Consequently, the bypass ratio influences the fan power requirement.

The temperature difference T24 - T2 describes the cumulative total temperature increase along the low-pressure core compression path. It provides information about the specific energy transferred to that airflow.

At fixed LPT inlet enthalpy, gas mass flow and mechanical efficiency, an increase in required low-pressure shaft power requires greater turbine enthalpy extraction and therefore lower LPT outlet enthalpy.

However, changes in fuel flow, turbine inlet conditions, mass flow and engine control may modify this relationship.

There is no universal positive or negative relationship between T24 and T50 across operating cycles.

## Shaft dynamics

A net torque imbalance changes fan speed; speed alone cannot identify driving or resisting torque. Changes in Nf can influence P15 and airflow distribution depending on maps and control. The NASA ITB architecture is an example of equilibrium power matching, not a C-MAPSS station model. See REL-DYN-TORQUE.

## Sources
- relation_composants_turboreacteur-10-28.pdf, page PDF 10, Eq. 3.23–3.30.
- energy_and_performance_analysis_turbofan.pdf, page PDF 4, §3.6.
- Cantwell, B. J. (2024). AA283 — Chapter 5, turbine-compressor-fan matching.
- El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.4.
- Cantwell, B. J. (2024). AA283 — Chapter 5, turbine-compressor-fan matching, pp. 21 and 36.
- El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.4, PDF pp. 55–56.
- AP3456, Volume 3 — Propulsion, Chapters 6 and 8.
