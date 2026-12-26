---
{
  "id": "SENSOR-BPR",
  "title": "BPR — Bypass ratio",
  "scope": "C-MAPSS candidate metadata; provenance to verify",
  "validation_status": "draft",
  "sources": [
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "row BPR"
    }
  ]
}
---
# BPR — Bypass ratio

Original table terminology: Bypass ratio. Unit: dimensionless. Associated knowledge: FAN. Interpretation: bypass/core mass flow ratio; FAN.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

## Bypass ratio and airflow distribution

**Related sensors:** BPR, Nf, NRf, P15, P2.

The bypass ratio is defined as:

BPR = bypass_air_mass_flow / core_air_mass_flow

An increasing bypass ratio may result from increasing bypass airflow, decreasing core airflow, or simultaneous changes in both.

Fan operating conditions influence the distribution of airflow between the bypass duct and engine core.

P15 represents total pressure in the bypass duct, but it does not directly measure bypass mass flow rate.

An increase in P15 does not necessarily imply an increase in BPR.

Bypass ratio variations within one engine must be distinguished from design comparisons between engines with different nominal bypass ratios.

## Sources
- tableau_sensors_un.pdf, page PDF 1, row BPR.
