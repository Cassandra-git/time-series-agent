---
{
  "id": "SENSOR-T2",
  "title": "T2 — Total temperature at fan inlet",
  "scope": "C-MAPSS candidate metadata; provenance to verify",
  "validation_status": "draft",
  "sources": [
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "row T2"
    },
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 1.5 and 4.1.1."
    },
    {
      "reference": "Cantwell, B. J. (2024). AA283 — Chapter 5, Sections 5.2 and 5.5."
    }
  ]
}
---
# T2 — Total temperature at fan inlet

Original table terminology: Total temperature at fan inlet. Unit: °R. Associated knowledge: FAN. Interpretation: inlet thermal state; compare operating conditions.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

## Physical significance and engineering applications

T2 is the total temperature of the airflow entering the fan. Total temperature includes both the static thermal state and the kinetic energy contribution of the airflow.

For a calorically perfect gas:

Tt = T + V²/(2 × cp)

T2 provides the upstream thermal reference for the core compression system.

The difference T24 - T2 characterizes the cumulative temperature increase along the low-pressure core compression path.

The difference T30 - T2 characterizes the cumulative temperature increase along the overall core compression path.

The ratios T24/T2 and T30/T2 describe the corresponding total temperature ratios.

Constant T2 does not imply constant compressor outlet temperatures because compressor work, pressure ratios and efficiencies may vary independently of the recorded inlet temperature.

T2 is also relevant to corrected rotational speed calculations, subject to the reference temperature and station conventions used by the simulator.

## Sources
- tableau_sensors_un.pdf, page PDF 1, row T2.
- El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 1.5 and 4.1.1.
- Cantwell, B. J. (2024). AA283 — Chapter 5, Sections 5.2 and 5.5.
