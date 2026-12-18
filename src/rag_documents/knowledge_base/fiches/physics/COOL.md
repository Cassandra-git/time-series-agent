---
{
  "scope": "gas turbine cooling; aircraft examples, C-MAPSS layout unverified",
  "validation_status": "draft",
  "id": "COOL",
  "title": "Turbine cooling, bleed extraction and mixing",
  "sources": [
    {
      "document": "refroidissement_turbines_gaz.pdf",
      "pdf_page": 1,
      "locator": "Introduction"
    },
    {
      "document": "refroidissement_turbines_gaz.pdf",
      "pdf_page": 2,
      "locator": "§1–1.1"
    },
    {
      "document": "tableau_sensors_un.pdf",
      "pdf_page": 1,
      "locator": "W31,W32"
    },
    {
      "reference": "Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Sections III.C and III.E."
    },
    {
      "reference": "Connolly et al. (2010). NASA/TM-2010-216069, compressor bleed and turbine cooling models."
    },
    {
      "reference": "Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.C, Equations 7–8, and Section III.E, Equation 11."
    }
  ]
}
---
# Turbine cooling, bleed extraction and mixing

Internal convection, multipass channels with turbulence promoters, pin fins, impingement cooling (jets impactants) and external film cooling are techniques described for gas turbine blades and vanes, including aircraft-engine examples. Cooling aims to maintain metal temperature compatible with material limits. The actual cooling layout depends on manufacturer and machine.

W31 and W32 denote HPT and LPT coolant bleed in the supplied sensor table. Their variation cannot establish blade metal temperature or cooling-hole blockage. A quantitative prediction requires coolant inlet state, gas state, geometry and heat-transfer model. Do not assume bypass air supplies the cooling circuit.



## Mass and energy balances

Compressed air may be extracted from the compressor to supply turbine cooling or other engine systems.

For a steady compressor with one main outlet and one bleed outlet:

mass_flow_in = mass_flow_main + mass_flow_bleed

For an adiabatic compressor, the shaft power transferred to the airflow is:

Power_compressor = mass_flow_main × ht_main + mass_flow_bleed × ht_bleed - mass_flow_in × ht_in

The thermodynamic state of the extracted air depends on the compressor stage from which it is removed.

Bleed air extracted before the compressor outlet may have lower total enthalpy and total pressure than the main compressor outlet flow.

For simplified adiabatic mixing of hot gas and cooling air without shaft work:

mass_flow_mix = mass_flow_hot + mass_flow_cool

ht_mix = (mass_flow_hot × ht_hot + mass_flow_cool × ht_cool)/(mass_flow_hot + mass_flow_cool)

At fixed hot gas conditions and cooling air enthalpy, increasing the cooling mass flow decreases the mixed total enthalpy if the cooling air enthalpy is lower than the hot gas enthalpy.

However, turbine cooling also affects aerodynamic losses, turbine work extraction, component matching and metal temperatures.

W31 and W32 represent cooling bleed mass flows associated with the high-pressure and low-pressure turbines.

htBleed represents a bleed enthalpy quantity whose exact measurement convention must be verified.

An increase in W31 or W32 does not necessarily produce a decrease in T50 because combustion conditions, turbine work and gas mass flow may also change.

Cooling effectiveness depends on coolant temperature, pressure, flow, geometry and hot gas conditions. Gas mixing temperature is distinct from blade metal temperature.

## Sources
- refroidissement_turbines_gaz.pdf, page PDF 1, Introduction.
- refroidissement_turbines_gaz.pdf, page PDF 2, §1–1.1.
- tableau_sensors_un.pdf, page PDF 1, W31,W32.
- Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Sections III.C and III.E.
- Connolly et al. (2010). NASA/TM-2010-216069, compressor bleed and turbine cooling models.
- Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.C, Equations 7–8, and Section III.E, Equation 11.
