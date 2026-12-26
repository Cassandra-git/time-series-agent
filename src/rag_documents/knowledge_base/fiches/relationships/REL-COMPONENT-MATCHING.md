---
{
  "id": "REL-COMPONENT-MATCHING",
  "title": "Gas turbine component matching and off-design operation",
  "validation_status": "draft",
  "scope": "turbofan",
  "sources": [
    {
      "reference": "Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Sections III, IV and V."
    },
    {
      "reference": "Connolly et al. (2010). NASA/TM-2010-216069, spool dynamics, Equations 25–26."
    },
    {
      "reference": "Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, Introduction and Correlations with Speed."
    }
  ]
}
---
# Gas turbine component matching and off-design operation

Gas turbine components operate as a coupled thermodynamic and mechanical system.

The operating point of each component depends on the states of upstream and downstream components, shaft power balances, mass conservation and engine control inputs.

Compressor and turbine performance maps describe the possible operating states of individual components.

Component matching determines a compatible system operating point satisfying mass flow continuity and mechanical power balances.

For a conventional two-spool turbofan, the high-pressure turbine is mechanically coupled to the high-pressure compressor, while the low-pressure turbine drives the fan and low-pressure compressor.

At steady state, turbine torque balances compressor torque and other resisting torques on each shaft.

During transient operation, a net torque imbalance changes shaft rotational speed.

Changing fuel flow modifies combustion energy input and can change turbine power, shaft speeds, compressor operating points, pressures and temperatures.

Changing inlet conditions can also modify the operating points of several components simultaneously.

Consequently, a variation in one engine measurement can be associated with variations in several other measurements without representing a direct causal relationship between those sensors.

Constant inlet conditions do not guarantee constant internal operating conditions.

Off-design performance relationships depend on the engine architecture, component maps, control strategy and operating regime.

General physical principles can contextualize observed sensor variations, but exact numerical predictions require an appropriate engine model and sufficient operating data.

## Sources
- Chapman et al. Practical Techniques for Modeling Gas Turbine Engine Performance, Sections III, IV and V.
- Connolly et al. (2010). NASA/TM-2010-216069, spool dynamics, Equations 25–26.
- Kurzke, J. (2011). Correlations Hidden in Compressor Maps. ASME GT2011-45519, Introduction and Correlations with Speed.
