---
{
  "id": "REL-THERMODYNAMIC-CYCLE",
  "title": "Thermodynamic cycle of a turbofan engine",
  "validation_status": "draft",
  "scope": "turbofan",
  "sources": [
    {
      "reference": "Cantwell, B. J. (2024). AA283 — Chapter 5: The Turbofan Cycle, pp. 16–22 and 32–36."
    },
    {
      "reference": "Étude thermodynamique globale d'un turboréacteur, Chapter II, printed pp. 16–20."
    },
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 4.1 and 4.4."
    }
  ]
}
---
# Thermodynamic cycle of a turbofan engine

A turbofan engine operates according to an open gas turbine cycle based on the Brayton cycle. The working fluid undergoes successive compression, combustion and expansion processes.

In the core flow path, the fan and low-pressure compressor increase the total enthalpy of the incoming air. The high-pressure compressor further increases its total pressure and total temperature. Fuel combustion increases the total enthalpy of the working fluid. The high-pressure and low-pressure turbines extract mechanical energy from the hot gases to drive the compressors and fan.

In the ideal Brayton cycle, compression and expansion are isentropic, while heat addition occurs at constant pressure. In a real engine, compression and expansion involve irreversible losses, and combustion produces a total pressure loss.

In the C-MAPSS sensor nomenclature:

- T2 represents the fan inlet total temperature.
- T24 represents the LPC outlet total temperature.
- T30 represents the HPC outlet total temperature.
- T50 represents the LPT outlet total temperature.

T30 is normally higher than T24 during powered compression. The combustion outlet temperature is higher than the compressor outlet temperature during normal heat addition. The turbine outlet temperature is lower than the turbine inlet temperature during work extraction.

However, no universal ordering between T30 and T50 can be established because combustion adds energy between these measurement stations, while the turbines subsequently extract energy.

Spatial temperature differences between engine stations must not be confused with temporal temperature variations across operating cycles.

## Sources
- Cantwell, B. J. (2024). AA283 — Chapter 5: The Turbofan Cycle, pp. 16–22 and 32–36.
- Étude thermodynamique globale d'un turboréacteur, Chapter II, printed pp. 16–20.
- El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 4.1 and 4.4.
