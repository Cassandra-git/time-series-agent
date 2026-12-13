---
{
  "id": "STAT-TREND",
  "title": "Sensor trend — linear temporal regression and drift",
  "scope": "test-bench method; statistical transfer conditional",
  "validation_status": "draft_source_reviewed",
  "sources": [
    {
      "document": "RobustMonitoringofTurbofanSensors_deux.pdf",
      "pdf_page": 2,
      "locator": "Dealing with trends"
    }
  ]
}
---
# Sensor trend — linear temporal regression and drift

Documented method — Lacaille estimates a local trend using linear temporal regression over a buffer of past observations, then compares it with a confidence interval around the normal tendency (S11, PDF p.2, Dealing with trends). The paper distinguishes sensor deterioration from normal wear, speed or consumption trends. This is a test-bench monitoring method; its statistical assumptions and transfer to cycle-indexed C-MAPSS observations require validation.

## Sources
- RobustMonitoringofTurbofanSensors_deux.pdf, page PDF 2, Dealing with trends.
