---
{
  "id": "REL-P30-PS30",
  "title": "P30 and Ps30 — HPC outlet total/static pressure",
  "scope": "turbofan",
  "validation_status": "draft_source_reviewed",
  "sources": [
    {
      "document": "relation_composants_turboreacteur-10-28.pdf",
      "pdf_page": 2,
      "locator": "§2.2"
    },
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "P30, Ps30"
    }
  ]
}
---
# P30 and Ps30 — HPC outlet total/static pressure

Physical principle and sensor mapping — P30 is HPC outlet total pressure and Ps30 is HPC outlet static pressure in the supplied table (S12, p.1). NASA S10 §2.2 defines total pressure through reversible adiabatic deceleration and relates it to static pressure and Mach number for a perfect gas. Application to these two variables requires a common flow state and compatible absolute pressure units. Neither the source nor the sensor table establishes a specific fault signature or mass-flow change. See EQ-TOTAL for the source equation.

## Sources
- relation_composants_turboreacteur-10-28.pdf, page PDF 2, §2.2.
- tableau_sensors_un.pdf, page PDF 1, P30, Ps30.
