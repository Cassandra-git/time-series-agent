---
{
  "scope": "turbofan",
  "validation_status": "draft",
  "id": "FAN",
  "title": "Fan — operation and tip speed",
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
    },
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "Nf, BPR"
    }
  ]
}
---
# Fan — operation and tip speed

The fan transfers mechanical work to the air. Bypass ratio (BPR) is the bypass mass flow divided by core mass flow. Fan pressure ratio is a total-pressure ratio across the fan. In a conventional two-spool architecture, the low-pressure turbine drives the fan and LPC; a geared configuration permits different rotational speeds.

C-MAPSS candidate variables: Nf, NRf, Nf_dmd, PCNfR_dmd, T2, P2, P15, BPR. P15 is bypass-duct total pressure, not necessarily the exact fan exit station. A change in Nf does not determine BPR or thrust without operating conditions and component maps. See REL-LP.

## Fan geometry and speed

V_tip = 2 × pi × Nf × r_tip / 60 (Nf in rpm, radius in m). At fixed radius, tip speed is proportional to Nf. At fixed tip speed, a larger radius requires lower fan speed. This is a design comparison, not a trend of BPR within an engine. Lu et al. discuss implications for LPC/LPT stage count and shaft torque; a gearbox permits different fan and LP turbomachinery speeds.

## Sources
- thermodynamic_analysis_turbofan_engine_un.pdf, page PDF 1, Introduction.
- etude_thermodynamique_turboreacteur_un.pdf, page PDF 2, §1.1.
- tableau_sensors_un.pdf, page PDF 1, sensor table.
- tableau_sensors_un.pdf, page PDF 1, Nf, BPR.
