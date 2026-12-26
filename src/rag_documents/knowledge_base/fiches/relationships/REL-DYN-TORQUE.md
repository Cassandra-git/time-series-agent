---
{
  "id": "REL-DYN-TORQUE",
  "title": "Fuel flow, turbine torque and spool speed — réponse transitoire",
  "scope": "documented model or transient mechanism; not universal C-MAPSS signature",
  "validation_status": "draft",
  "sources": [
    {
      "id": "S16",
      "url": "https://ntrs.nasa.gov/api/citations/20220016302/downloads/TransientOptimization_7.pdf#page=1",
      "locator": "p.1, Introduction"
    },
    {
      "reference": "Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.H, Equation 15."
    },
    {
      "reference": "Connolly et al. (2010). NASA/TM-2010-216069, Equations 25–26."
    }
  ]
}
---
# Fuel flow, turbine torque and spool speed — réponse transitoire

In the two-shaft gas turbine mechanism described by Kratz, a fuel-flow change alters turbine gas-path energy and extracted power. During acceleration or deceleration, compressor and turbine torques temporarily differ, changing shaft speed. Shaft inertia prevents an instantaneous speed response. This mechanism concerns power transients, not a quantified delay between C-MAPSS cycle samples.


Source: S16 — p.1, Introduction — https://ntrs.nasa.gov/api/citations/20220016302/downloads/TransientOptimization_7.pdf#page=1


## Shaft rotational dynamics and mechanical equilibrium

The rotational dynamics of an engine shaft follow the angular momentum balance:

J × d(omega)/dt = torque_turbine - torque_compressor - torque_other

where J is the shaft moment of inertia and omega is angular velocity.

For shaft speed N expressed in rpm:

dN/dt = 60/(2 × pi × J) × net_torque

When turbine torque exceeds the total resisting torque, the shaft accelerates.

When turbine torque is lower than the total resisting torque, the shaft decelerates.

At steady state, the net torque is zero and rotational speed remains constant.

Constant rotational speed does not imply zero mechanical power. Turbine and compressor powers can be large while their torques remain balanced.

The high-pressure and low-pressure shafts have separate mechanical balances but remain coupled through the engine gas path.

Nf and Nc describe the corresponding physical rotational speeds.

Successive C-MAPSS operating cycles must not automatically be interpreted as equally spaced physical time measurements in seconds.

A speed variation between operating cycles does not directly provide instantaneous shaft acceleration or net torque without appropriate timing information.

## Sources
- Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Section III.H, Equation 15.
- Connolly et al. (2010). NASA/TM-2010-216069, Equations 25–26.
