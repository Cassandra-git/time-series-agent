---
{
  "id": "SENSOR-htBleed",
  "title": "htBleed — Bleed enthalpy",
  "scope": "C-MAPSS candidate metadata; provenance to verify",
  "validation_status": "draft",
  "sources": [
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "row htBleed"
    }
  ]
}
---
# htBleed — Bleed enthalpy

Original table terminology: Bleed enthalpy. Unit: unspecified. Associated knowledge: COOL. Interpretation: unit and exact bleed station unknown.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

## Bleed air enthalpy and thermal conditions

**Related sensors:** htBleed, T30, W31, W32.

Specific enthalpy represents the energy content of a flowing fluid associated with its internal energy and flow work.

For a calorically perfect gas:

h = cp * T

For approximately constant specific heat, increasing air temperature corresponds to increasing specific enthalpy.

Bleed air enthalpy is relevant to the energy balance of cooling airflow and other air extraction systems.

The cooling capacity of bleed air depends on both its thermal state and mass flow rate.

The exact extraction station, unit and static or total enthalpy convention of htBleed must be verified before deriving a quantitative relationship with T30, W31 or W32.

## Sources
- tableau_sensors_un.pdf, page PDF 1, row htBleed.
