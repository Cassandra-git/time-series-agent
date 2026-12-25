---
{
  "id": "REL-T30-T50",
  "title": "Thermodynamic relationship between HPC outlet and LPT outlet temperatures",
  "validation_status": "draft",
  "scope": "turbofan",
  "sources": [
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 4.1.3, 4.1.4 and 4.4."
    },
    {
      "reference": "Cantwell, B. J. (2024). AA283 — Chapter 5, pp. 19–22 and 34–36."
    }
  ]
}
---
# Thermodynamic relationship between HPC outlet and LPT outlet temperatures

T30 measures the total temperature at the high-pressure compressor outlet. T50 measures the total temperature at the low-pressure turbine outlet.

Between these stations, the working fluid passes through the combustion chamber, high-pressure turbine and low-pressure turbine.

The combustion chamber increases total enthalpy through fuel energy addition. The turbines subsequently decrease total enthalpy by extracting mechanical work.

For a simplified core flow without cooling injection or additional bleed:

ht50 = ht4 - w_HPT - w_LPT

where ht4 is the combustor outlet total enthalpy.

The simplified combustor energy balance gives:

ht4 = (ht30 + eta_b × f × LHV)/(1 + f)

Combining these relationships gives:

ht50 = (ht30 + eta_b × f × LHV)/(1 + f) - w_HPT - w_LPT

The relationship between T30 and T50 therefore depends on:

- Compressor outlet total enthalpy.
- Fuel-to-air ratio and combustion efficiency.
- High-pressure turbine work extraction.
- Low-pressure turbine work extraction.
- Gas thermodynamic properties.
- Cooling and bleed flows.

At fixed fuel-to-air ratio and turbine specific work, increasing compressor outlet enthalpy increases turbine outlet enthalpy in the simplified model.

However, these quantities are coupled through engine operation and control. Their simultaneous variations can alter the relationship between T30 and T50.

A positive correlation between T30 and T50 is physically compatible with shared thermodynamic influences but does not establish a unique causal relationship.

The difference T50 - T30 must not be interpreted as the temperature rise across the combustion chamber or the temperature drop across a turbine.

## Sources
- El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 4.1.3, 4.1.4 and 4.4.
- Cantwell, B. J. (2024). AA283 — Chapter 5, pp. 19–22 and 34–36.
The combined enthalpy relationship is derived from the simplified combustor and turbine energy balances.
