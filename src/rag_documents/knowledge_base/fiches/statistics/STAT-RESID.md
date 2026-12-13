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

## Sources à contrôler
- RobustMonitoringofTurbofanSensors_deux.pdf, page PDF 1, Abstract.
- RobustMonitoringofTurbofanSensors_deux.pdf, page PDF 3, §3, Features extraction.
