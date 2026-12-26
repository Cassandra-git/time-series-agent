---
{
  "id": "EQ-MASS-FLOW",
  "title": "Mass flow rate and conservation of mass",
  "validation_status": "draft",
  "scope": "turbofan",
  "sources": [
    {
      "reference": "Connolly, J. W., Kopasakis, G., and Lemon, K. A. (2010). Turbofan Volume Dynamics Model for Investigations of Aero-Propulso-Servo-Elastic Effects in a Supersonic Commercial Transport. NASA/TM-2010-216069. Conservation equations, Equations 1–3."
    },
    {
      "reference": "Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, Compressor Map Basics, pp. 2–3."
    }
  ]
}
---
# Mass flow rate and conservation of mass

Mass flow rate is the mass of fluid passing through a cross-sectional area per unit time. It is expressed in kg/s or lbm/s.

For uniform flow normal to a cross-sectional area:

mass_flow = rho × A × V

where rho is static density, A is flow area and V is flow velocity.

For an ideal gas:

rho = P_static/(R × T_static)

Combining these equations gives:

mass_flow = P_static × A × V/(R × T_static)

At constant area, velocity and static temperature, increasing static pressure increases mass flow.

At constant area, velocity and static pressure, increasing static temperature decreases mass flow.

These are conditional relationships. Pressure, temperature, density and velocity generally vary simultaneously during engine operation.

The conservation of mass for a control volume is:

dm/dt = sum(mass_flow_in) - sum(mass_flow_out)

Under steady-state conditions, total incoming mass flow equals total outgoing mass flow.

In a turbofan, mass conservation must account for core airflow, bypass airflow, fuel addition, compressor bleed extraction and turbine cooling injection.

Mass flow is not mechanical work. Specific work is energy transferred per unit mass, while power is the rate of energy transfer.

The standard C-MAPSS measurements do not directly provide all flow areas and local flow velocities required to reconstruct absolute airflow from pressure and temperature measurements alone.

## Sources
- Connolly, J. W., Kopasakis, G., and Lemon, K. A. (2010). Turbofan Volume Dynamics Model for Investigations of Aero-Propulso-Servo-Elastic Effects in a Supersonic Commercial Transport. NASA/TM-2010-216069. Conservation equations, Equations 1–3.
- Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, Compressor Map Basics, pp. 2–3.
