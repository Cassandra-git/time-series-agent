---
{
  "id": "SENSOR-Phi",
  "title": "Phi — Ratio of fuel flow to Ps30",
  "scope": "C-MAPSS candidate metadata; provenance to verify",
  "validation_status": "draft",
  "sources": [
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "row Phi"
    }
  ]
}
---
# Phi — Ratio of fuel flow to Ps30

Original table terminology: Ratio of fuel flow to Ps30. Unit: pps/psi. Associated knowledge: COMB. Interpretation: COMB; verify unit convention.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

## Fuel flow reconstruction and trend interpretation

**Related sensors:** Phi, Ps30, farB, Nc, Nf.

Phi is defined as fuel flow divided by HPC outlet static pressure:

Phi = fuel_flow / Ps30

Consequently:

fuel_flow = Phi * Ps30

An increasing Phi does not necessarily indicate increasing fuel flow because Ps30 may also change.

At constant Ps30, an increase in Phi corresponds to increasing fuel flow.

At constant fuel flow, decreasing Ps30 increases Phi.

The product Phi * Ps30 can be used to reconstruct the corresponding fuel flow when the original variables have compatible units and have not been independently normalized.

Fuel flow and combustor fuel-to-air ratio farB are different quantities. Their relationship also depends on combustor airflow.

## Sources
- tableau_sensors_un.pdf, page PDF 1, row Phi.
