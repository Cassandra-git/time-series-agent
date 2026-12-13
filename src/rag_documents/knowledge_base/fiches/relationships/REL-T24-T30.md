---
{
  "id": "REL-T24-T30",
  "title": "T24 and T30 — HPC temperature rise and trend",
  "scope": "turbofan",
  "validation_status": "draft_source_reviewed",
  "sources": [
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "T24,T30,P30,Ps30"
    },
    {
      "document": "energy_and_performance_analysis_turbofan.pdf",
      "pdf_page": 4,
      "locator": "Eq. 4"
    }
  ]
}
---
# T24 and T30 — HPC temperature rise and trend

Sensor mapping — T24 is LPC outlet total temperature and T30 is HPC outlet total temperature (S12, p.1). The compressor cycle relation in S05 Eq.4 links temperature ratio, pressure ratio and isentropic efficiency. Conditional application: if T24 represents HPC inlet total temperature, rising T30 at stable T24 indicates a larger temperature rise. It does not uniquely establish efficiency loss. P30 is outlet total pressure; the table does not explicitly provide HPC inlet total pressure. This prevents identification of the exact compressor pressure ratio from these three variables alone. No temporal delay is established by the cycle equation.

## Sources
- tableau_sensors_un.pdf, page PDF 1, T24,T30,P30,Ps30.
- energy_and_performance_analysis_turbofan.pdf, page PDF 4, Eq. 4.
