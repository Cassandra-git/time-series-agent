---
{
  "id": "FAN",
  "title": "Fan — ventilateur, bypass ratio and fan pressure ratio",
  "scope": "turbofan",
  "validation_status": "draft",
  "sources": [
    {
      "document": "thermodynamic_analysis_turbofan_engine_un.pdf",
      "pdf_page": 1,
      "locator": "Introduction"
    },
    {
      "document": "etude_thermodynamique_turboreacteur_un.pdf",
      "pdf_page": 2,
      "locator": "§1.1"
    },
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "sensor table"
    }
  ]
}
---
# Fan — ventilateur, bypass ratio and fan pressure ratio

The fan transfers mechanical work to the air. Bypass ratio (BPR) is the bypass mass flow divided by core mass flow. Fan pressure ratio is a total-pressure ratio across the fan. In a conventional two-spool architecture, the low-pressure turbine drives the fan and LPC; a geared configuration permits different rotational speeds.

C-MAPSS candidate variables: Nf, NRf, Nf_dmd, PCNfR_dmd, T2, P2, P15, BPR. P15 is bypass-duct total pressure, not necessarily the exact fan exit station. A change in Nf does not determine BPR or thrust without operating conditions and component maps. See REL-FAN, REL-LP.

## Sources à contrôler
- thermodynamic_analysis_turbofan_engine_un.pdf, page PDF 1, Introduction.
- etude_thermodynamique_turboreacteur_un.pdf, page PDF 2, §1.1.
- tableau_sensors_un.pdf, page PDF 1, sensor table.
