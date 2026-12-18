---
{
  "id": "SENSOR-farB",
  "title": "farB — Burner fuel-air ratio",
  "scope": "C-MAPSS candidate metadata; provenance to verify",
  "validation_status": "draft",
  "sources": [
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "row farB"
    }
  ]
}
---
# farB — Burner fuel-air ratio

Original table terminology: Burner fuel-air ratio. Unit: dimensionless. Associated knowledge: COMB. Interpretation: COMB.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

## Fuel-to-air ratio and combustion energy

**Related sensors:** farB, Phi, Ps30, T30, T50.

The combustor fuel-to-air ratio represents the ratio of fuel mass flow rate to the corresponding combustion airflow mass flow rate.

An increase in farB may result from increasing fuel flow, decreasing airflow, or both.

At comparable inlet conditions and combustion efficiency, increasing fuel-to-air ratio tends to increase combustion outlet temperature.

The fuel-to-air ratio is not equivalent to Phi, which normalizes fuel flow by HPC outlet static pressure.

An increasing farB does not independently establish increasing fuel consumption or increasing T50.

Interpretation requires consideration of airflow, combustion inlet temperature, turbine expansion and engine control.

## Sources
- tableau_sensors_un.pdf, page PDF 1, row farB.
