---
{
  "id": "HPC",
  "title": "High-pressure compressor (HPC) — compresseur haute pression",
  "scope": "turbofan",
  "validation_status": "draft",
  "sources": [
    {
      "document": "relation_composants_turboreacteur-10-28.pdf",
      "pdf_page": 2,
      "locator": "§2.2"
    },
    {
      "document": "relation_composants_turboreacteur-10-28.pdf",
      "pdf_page": 10,
      "locator": "§3.8"
    },
    {
      "document": "energy_and_performance_analysis_turbofan.pdf",
      "pdf_page": 4,
      "locator": "§3.2–3.6"
    },
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "sensor table"
    }
  ]
}
---
# High-pressure compressor (HPC) — compresseur haute pression

The HPC increases core-flow total pressure before combustion by receiving mechanical work from the high-pressure spool. The associated C-MAPSS outlet variables are T30 (total temperature), P30 (total pressure), Ps30 (static pressure). T24 describes LPC outlet total temperature; Nc and NRc describe core speed and corrected core speed, respectively.

Relevant physical principles: steady-flow energy balance, compressible flow, isentropic and polytropic compression, shaft power balance. See EQ-COMP, EQ-TOTAL, REL-T24-T30, REL-P30-PS30, REL-HP. A rising T30 at unchanged T24 is not a unique signature of HPC degradation. Inlet total pressure, mass flow, operating point and efficiency must be considered.

## Sources à contrôler
- relation_composants_turboreacteur-10-28.pdf, page PDF 2, §2.2.
- relation_composants_turboreacteur-10-28.pdf, page PDF 10, §3.8.
- energy_and_performance_analysis_turbofan.pdf, page PDF 4, §3.2–3.6.
- tableau_sensors_un.pdf, page PDF 1, sensor table.
