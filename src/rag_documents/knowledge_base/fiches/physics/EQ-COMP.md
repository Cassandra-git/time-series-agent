---
{
  "id": "EQ-COMP",
  "title": "Compressor isentropic efficiency — rendement isentropique et rapport de compression",
  "scope": "turbofan",
  "validation_status": "draft_source_reviewed",
  "sources": [
    {
      "document": "energy_and_performance_analysis_turbofan.pdf",
      "pdf_page": 4,
      "locator": "Eq. (3)–(5)"
    },
    {
      "document": "relation_composants_turboreacteur-10-28.pdf",
      "pdf_page": 2,
      "locator": "§2.2"
    }
  ]
}
---
# Compressor isentropic efficiency — rendement isentropique et rapport de compression

Physical law — In the parametric turbofan cycle model of Cihangir et al., compressor isentropic efficiency is $\eta_{isen,comp}=(\pi_{comp}^{(\gamma_c-1)/\gamma_c}-1)/(\tau_{comp}-1)$ (S05, PDF p.4, Eq. 4, visually checked). The pressure ratio is outlet/inlet total pressure and the temperature ratio is outlet/inlet total temperature (S10, PDF p.2, §2.2). Gamma is the specific heat ratio of cold air. Use absolute temperatures and pressures. This is a constant-property cycle relation, not a transient response model.

Interpretation (conditional deduction from Eq. 4): at fixed inlet temperature and pressure ratio above unity, a lower isentropic efficiency corresponds to a higher outlet temperature. This does not establish the response of a regulated engine.

## Sources
- energy_and_performance_analysis_turbofan.pdf, page PDF 4, Eq. (3)–(5).
- relation_composants_turboreacteur-10-28.pdf, page PDF 2, §2.2.
