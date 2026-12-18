---
{
  "id": "STAT-TREND",
  "title": "Sensor trend — linear temporal regression and drift",
  "scope": "test-bench method; statistical transfer conditional",
  "validation_status": "draft",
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

## Spatial thermodynamic relationships and temporal trends

A spatial thermodynamic relationship describes the evolution of fluid properties between different engine stations.

A temporal trend describes the evolution of a variable at a given station over successive observations.

For example, T30 being higher than T24 is consistent with normal compression. However, an increasing T30 over successive engine cycles requires a separate explanation.

Changes in operating conditions, component efficiency, airflow, engine control and measurement errors can produce temporal trends.

Steady-state thermodynamic equations provide conditional interpretation mechanisms but do not independently predict the direction of long-term sensor trends.

Sensor trends should be compared under similar operating conditions whenever possible.

## Sources
- RobustMonitoringofTurbofanSensors_deux.pdf, page PDF 2, Dealing with trends.
