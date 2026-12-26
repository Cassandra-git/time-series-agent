---
{
  "id": "REL-TURBINE-PERFORMANCE",
  "title": "Turbine performance maps and HPT–LPT coupling",
  "scope": "turbofan",
  "validation_status": "draft",
  "sources": [
    {
      "reference": "Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.E, Equation 10, and Figure 11."
    },
    {
      "reference": "Connolly et al. (2010). NASA/TM-2010-216069, turbine component modeling."
    }
  ]
}
---
# Turbine performance maps and HPT–LPT coupling

Turbine performance depends on inlet thermodynamic conditions, rotational speed, gas mass flow, expansion ratio and efficiency.

A turbine performance map commonly relates corrected rotational speed and expansion pressure ratio to corrected mass flow and turbine efficiency.

For a simplified uncooled turbine:

specific_work = ht_in - ht_out

Power_turbine = mass_flow_gas × specific_work

The expansion pressure ratio and turbine efficiency determine the enthalpy drop for a given inlet thermodynamic state.

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

When turbine flow becomes choked, corrected mass flow may become relatively insensitive to further increases in expansion ratio. This does not imply constant physical mass flow under changing inlet conditions.

The turbine operating point is coupled to compressor power demand, combustion conditions and shaft speed.

Nf and Nc provide information about the rotational speeds of the low-pressure and high-pressure spools.

T50 describes the outlet total temperature of the low-pressure turbine.

The available C-MAPSS measurements do not provide all turbine inlet conditions, expansion ratios or gas mass flows required to identify the exact turbine map operating point.

A turbine map must not be reconstructed from T50 and rotational speed alone.

## HPT–LPT coupling

**Related sensors:** T50, Nc, Nf, W31, W32, farB.

The high-pressure turbine extracts energy from the combustion gases to drive the high-pressure compressor.

The gas leaving the HPT subsequently enters the LPT in a conventional two-spool turbofan without interstage combustion.

The thermodynamic outlet conditions of the HPT therefore influence the inlet conditions of the LPT.

The LPT extracts additional energy to drive the fan and low-pressure compressor.

T50 represents the total temperature after these successive expansion processes.

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

A variation in T50 cannot be uniquely attributed to one turbine because intermediate turbine temperatures and pressures are not directly available in the standard dataset.

For a simplified uncooled flow without interstage combustion, ht50 = ht_HPT_in - w_HPT - w_LPT. See EQ-TURB for expansion equations.

## Sources
- Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.E, Equation 10, and Figure 11.
- Connolly et al. (2010). NASA/TM-2010-216069, turbine component modeling.
