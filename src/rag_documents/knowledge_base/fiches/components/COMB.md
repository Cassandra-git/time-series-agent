---
{
  "scope": "turbofan",
  "validation_status": "draft",
  "id": "COMB",
  "title": "Combustion, fuel-air ratio and energy balance",
  "sources": [
    {
      "document": "Effects_of_air_to_fuel_ratio_on_parameters_of_combustor_used_for_gas_turbine.pdf",
      "pdf_page": 10,
      "locator": "§4.3, Fig.14–15"
    },
    {
      "document": "energy_and_performance_analysis_turbofan.pdf",
      "pdf_page": 4,
      "locator": "§3.4"
    },
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "sensor table"
    },
    {
      "document": "Effects_of_air_to_fuel_ratio_on_parameters_of_combustor_used_for_gas_turbine.pdf",
      "pdf_page": 10,
      "locator": "§4.3 Fig.14"
    },
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "farB, Phi, Ps30, T30, T50"
    },
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.1.3, PDF pp. 43–44."
    },
    {
      "reference": "Cantwell, B. J. (2024). AA283 — Chapter 5, p. 22."
    },
    {
      "reference": "AP3456, Volume 3 — Propulsion, Chapter 7: Combustion Systems, pp. 1–3."
    }
  ]
}
---
# Combustion, fuel-air ratio and energy balance

The main combustion chamber converts chemical fuel energy into an increase in the total enthalpy of the working fluid.

For a simplified steady-flow combustor without additional bleed or cooling streams:

mass_flow_air × ht_in + eta_b × mass_flow_fuel × LHV
= (mass_flow_air + mass_flow_fuel) × ht_out

where eta_b is the combustion efficiency and LHV is the lower heating value of the fuel.

Defining the fuel-to-air mass ratio as:

f = mass_flow_fuel/mass_flow_air

the energy balance becomes:

ht_in + eta_b × f × LHV = (1 + f) × ht_out

Using a constant-specific-heat approximation:

cp_air × Tt_in + eta_b × f × LHV
= (1 + f) × cp_gas × Tt_out

At fixed inlet temperature, gas properties and combustion efficiency, increasing fuel-to-air ratio generally increases combustor outlet total temperature within the normal operating range.

T30 represents the HPC outlet total temperature and can approximate the combustor inlet total temperature when intervening effects are negligible.

P30 represents the HPC outlet total pressure. Real combustion produces a total pressure loss, whereas the ideal Brayton cycle assumes constant-pressure heat addition.

The C-MAPSS farB variable describes burner fuel-to-air ratio according to the dataset convention. The phi variable describes fuel flow normalized by Ps30 and must not be confused with the equivalence ratio.

The standard sensor set does not directly provide combustor outlet total temperature.

## Interpretation

Combustor inlet temperature, air-to-fuel ratio and pressure ratio affect combustion performance. Aygun reports lower adiabatic flame temperature with increasing AFR in the studied turbofan range; this is not a prediction of T50. Neither farB nor phi directly measures flame temperature. Phi alone does not establish fuel flow direction. T50 also depends on turbine expansion, shaft demand and cooling.

## Sources
- Effects_of_air_to_fuel_ratio_on_parameters_of_combustor_used_for_gas_turbine.pdf, page PDF 10, §4.3, Fig.14–15.
- energy_and_performance_analysis_turbofan.pdf, page PDF 4, §3.4.
- tableau_sensors_un.pdf, page PDF 1, sensor table.
- Effects_of_air_to_fuel_ratio_on_parameters_of_combustor_used_for_gas_turbine.pdf, page PDF 10, §4.3 Fig.14.
- tableau_sensors_un.pdf, page PDF 1, farB, Phi, Ps30, T30, T50.
- El-Sadi, H. Aircraft Engine: Design and Analysis, Section 4.1.3, PDF pp. 43–44.
- Cantwell, B. J. (2024). AA283 — Chapter 5, p. 22.
- AP3456, Volume 3 — Propulsion, Chapter 7: Combustion Systems, pp. 1–3.
