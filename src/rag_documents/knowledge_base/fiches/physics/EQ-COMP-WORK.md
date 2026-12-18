---
{
  "id": "EQ-COMP-WORK",
  "title": "Compression work, shaft power and torque",
  "scope": "turbofan",
  "validation_status": "draft",
  "sources": [
    {
      "reference": "El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 1.1, 4.1.2 and 4.4."
    },
    {
      "reference": "Étude thermodynamique globale d'un turboréacteur, Chapter II, Section II.3."
    },
    {
      "reference": "Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, Torque and Efficiency."
    },
    {
      "reference": "Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.C, Equation 8."
    },
    {
      "reference": "Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, The Shape of Speed Lines, Torque and Efficiency, and Correlations with Speed, pp. 3, 6–8."
    },
    {
      "reference": "Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Sections III.C and III.H."
    }
  ]
}
---
# Compression work, shaft power and torque

The steady-flow energy equation relates compressor work input to the increase in total enthalpy of the working fluid.

For a steady, approximately adiabatic compressor with a single inlet and outlet:

w_c = ht_out - ht_in

For a calorically perfect gas with constant specific heat:

w_c = cp × (Tt_out - Tt_in)

The corresponding power transferred to the airflow is:

Power_c = mass_flow × w_c

where specific work is expressed in J/kg, mass flow in kg/s and power in W.

For the high-pressure compressor:

w_HPC ≈ cp_air × (T30 - T24)

For the overall core compression path:

w_core ≈ cp_air × (T30 - T2)

C-MAPSS temperatures expressed in degrees Rankine must be converted to kelvins when using specific heat in J/(kg·K).

Temperature differences are converted using:

delta_T_K = delta_T_R × 5/9

These equations allow the estimation of specific compression work at an individual operating cycle or across successive cycles of an engine.

Total compressor power cannot be determined without the corresponding mass flow rate.

Bleed extraction, variable gas properties and mechanical losses require more detailed energy balances.

## Speed and torque

The mechanical power transmitted by a rotating shaft is:

Power = torque × omega

where omega is angular velocity in rad/s.

For rotational speed N expressed in rpm:

omega = 2 × pi × N/60

For an adiabatic compressor without significant bleed extraction:

Power = mass_flow × specific_work

Consequently:

torque × omega = mass_flow × specific_work

The compressor specific work can be expressed using a dimensionless work coefficient:

psi = specific_work/u²

where u is the blade circumferential velocity.

For a fixed blade radius r:

u = omega × r

Therefore, under comparable aerodynamic conditions and approximately constant work coefficient:

specific_work is proportional to N²

For constant specific heat:

Tt_out - Tt_in = specific_work/cp

An increase in rotational speed can therefore increase compressor temperature rise and pressure ratio when comparable aerodynamic conditions and efficiencies are maintained.

However, the work coefficient depends on airflow, blade geometry, incidence and operating point. The quadratic speed relationship is not a universal law for arbitrary operating conditions.

For C-MAPSS, T30 - T24 provides an approximate indicator of HPC specific compression work, while Nc describes core rotational speed.

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

Neither rotational speed nor temperature rise alone determines shaft torque or total shaft power.

## Sources
- El-Sadi, H. Aircraft Engine: Design and Analysis, Sections 1.1, 4.1.2 and 4.4.
- Étude thermodynamique globale d'un turboréacteur, Chapter II, Section II.3.
- Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, Torque and Efficiency.
- Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.C, Equation 8.
- Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, The Shape of Speed Lines, Torque and Efficiency, and Correlations with Speed, pp. 3, 6–8.
- Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Sections III.C and III.H.
