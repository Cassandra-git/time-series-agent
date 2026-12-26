---
{
  "id": "SENSOR-epr",
  "title": "epr — Engine pressure ratio",
  "scope": "C-MAPSS candidate metadata; provenance to verify",
  "validation_status": "draft",
  "sources": [
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "row epr"
    }
  ]
}
---
# epr — Engine pressure ratio

Original table terminology: Engine pressure ratio. Unit: dimensionless. Associated knowledge: ARCH. Interpretation: numerator/denominator not specified in supplied table.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

## Engine pressure ratio and pressure reconstruction

**Related sensors:** epr, P2, T50.

The engine pressure ratio is defined as:

epr = P50 / P2

The corresponding numerator pressure can therefore be reconstructed as:

P50 = epr * P2

An increasing epr may result from increasing P50, decreasing P2, or a combination of both.

At constant P2, increasing epr corresponds to increasing P50.

At constant P50, decreasing P2 increases epr.

P50 is not independently listed among the standard C-MAPSS sensor variables.

Engine pressure ratio is a global engine pressure relationship and must not be confused with the HPC compression ratio.

Reconstruction requires original, compatible pressure units and unnormalized variables.

## Sources
- tableau_sensors_un.pdf, page PDF 1, row epr.
