---
{
  "id": "STAT-RESID",
  "title": "Sensor dependencies — residuals, correlation and operating context",
  "scope": "turbofan",
  "validation_status": "draft",
  "sources": [
    {
      "document": "RobustMonitoringofTurbofanSensors_deux.pdf",
      "pdf_page": 1,
      "locator": "Abstract"
    },
    {
      "document": "RobustMonitoringofTurbofanSensors_deux.pdf",
      "pdf_page": 3,
      "locator": "§3, Features extraction"
    }
  ]
}
---
# Sensor dependencies — residuals, correlation and operating context

Lacaille §3 proposes analyzing pressure or temperature curves against shaft speed as an alternative to time, and regressing each sensor on simultaneous measurements to analyze residuals. A residual is observed minus model-predicted measurement (standard statistical definition). A large residual indicates disagreement with the reference model, not proof of a specific failed component. Dependent faulty measurements can contaminate the model. The paper describes a test-bench setting; validation is needed for C-MAPSS cycle data.

Correlation or lag between T24 and T30, or Nc and P30, can arise from common operating conditions or control. Correlation does not establish causal direction. Compare within regimes and account for shared trends and autocorrelation.

## Physical relationships and multivariate residuals

Physical relationships between engine variables can support multivariate monitoring.

A reference model may estimate an expected sensor value from related variables and operating conditions.

The difference between the observed value and the expected value defines a residual:

residual = observed_value - expected_value

For example, an expected T30 may be estimated from T24, pressure-related variables, rotational speed and operating conditions.

A persistent residual trend indicates that the observed relationship differs from the reference behavior.

Such a deviation may result from component degradation, changing operating conditions, sensor errors or model limitations.

Correlation and temporal precedence alone do not establish physical causality.

A lag measured in C-MAPSS cycles must not be interpreted directly as a physical propagation delay in seconds.

## Sources
- RobustMonitoringofTurbofanSensors_deux.pdf, page PDF 1, Abstract.
- RobustMonitoringofTurbofanSensors_deux.pdf, page PDF 3, §3, Features extraction.
