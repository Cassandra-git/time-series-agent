---
{
  "id": "EQ-CORRECTED-PARAMETERS",
  "title": "Corrected rotational speed and mass flow",
  "scope": "turbofan",
  "validation_status": "draft",
  "sources": [
    {
      "reference": "Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, Compressor Map Basics, pp. 2–3."
    },
    {
      "reference": "Connolly et al. (2010). NASA/TM-2010-216069, compressor characteristic equations."
    },
    {
      "reference": "Chapman, J. W., Lavelle, T. M., and Litt, J. S. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.C."
    }
  ]
}
---
# Corrected rotational speed and mass flow

Gas turbine component performance depends on inlet total temperature and total pressure as well as physical rotational speed and mass flow.

Corrected quantities are used to compare turbomachinery operating conditions under different inlet thermodynamic states.

Define the normalized inlet conditions:

theta = Tt_in/T_ref

delta = Pt_in/P_ref

The conventional corrected rotational speed is:

N_corrected = N/sqrt(theta)

The conventional corrected mass flow is:

mass_flow_corrected = mass_flow × sqrt(theta)/delta

All temperatures and pressures must be absolute.

At constant physical rotational speed, increasing inlet total temperature decreases corrected rotational speed.

At constant physical mass flow and inlet pressure, increasing inlet total temperature increases corrected mass flow.

At constant physical mass flow and inlet temperature, increasing inlet total pressure decreases corrected mass flow.

Corrected rotational speed is related to blade circumferential velocity relative to the speed of sound.

Corrected mass flow is related to the aerodynamic flow conditions at the component inlet.

Nf and Nc represent physical fan and core rotational speeds in C-MAPSS. NRf and NRc represent their corrected counterparts.

The exact inlet station, reference values and normalization conventions used by C-MAPSS must be verified before reconstructing NRf or NRc from the available measurements.

Corrected quantities are not necessarily percentages of maximum rotational speed.

At fixed inlet temperature, actual and corrected speeds are proportional. Differences in trends may reflect thermal operating conditions rather than degradation.

## Sources
- Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, Compressor Map Basics, pp. 2–3.
- Connolly et al. (2010). NASA/TM-2010-216069, compressor characteristic equations.
- Chapman, J. W., Lavelle, T. M., and Litt, J. S. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.C.
