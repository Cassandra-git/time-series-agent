---
{
  "id": "REL-INLET-STATE",
  "title": "Engine inlet thermodynamic conditions",
  "validation_status": "draft",
  "scope": "turbofan",
  "sources": [
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 1.3, 1.5 and 4.1.1, PDF pp. 11–15 and 39–41."
    },
    {
      "reference": "AP3456, Volume 3 — Propulsion, Chapter 5: Intakes, pp. 1–3."
    }
  ]
}
---
# Engine inlet thermodynamic conditions

The engine inlet supplies airflow to the fan and compressor system. Its thermodynamic state depends on atmospheric conditions, flight velocity and inlet aerodynamic performance.

For a calorically perfect gas, the relationship between static temperature and total temperature is:

Tt = T × [1 + (gamma - 1)/2 × M²]

where M is the local Mach number.

The corresponding isentropic total-to-static pressure relationship is:

Pt/P = [1 + (gamma - 1)/2 × M²]^(gamma/(gamma - 1))

In an adiabatic inlet without shaft work, total temperature remains approximately constant along the flow path. Static temperature can increase when the airflow decelerates.

Real inlet losses reduce total pressure recovery without necessarily producing a significant change in total temperature.

T2 measures the total temperature at the fan inlet. It therefore depends on the incoming atmospheric temperature and the kinetic energy of the incoming airflow.

P2 represents the fan inlet pressure. Its exact static or total pressure convention must be verified before applying stagnation pressure equations.

Constant T2 and P2 measurements indicate stable recorded inlet quantities. They do not establish that shaft speeds, fuel flow, internal pressure ratios or component efficiencies remain constant.

Inlet temperature is also relevant to the interpretation of corrected rotational speeds.

## Sources
- El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 1.3, 1.5 and 4.1.1, PDF pp. 11–15 and 39–41.
- AP3456, Volume 3 — Propulsion, Chapter 5: Intakes, pp. 1–3.
