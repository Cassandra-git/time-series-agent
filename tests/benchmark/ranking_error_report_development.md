# Ranking error analysis

Development split — Supported questions

---

## Q004 — Where is T50 measured relative to the turbines?

Category: sensor_definitions
Difficulty: simple
Candidates: 47

### CROSS_ENCODER

Recall@5: 0.00%
Candidate recall: 100.00%

#### Expected chunks missed

**T50 — Total temperature at LPT outlet**

Chunk ID: 36f1a806cebef49ea2abfdbaf7d4578c72c6f2565a686e8f514e2c253ac5e89e

Ranks: {'vector': 6, 'bm25': 8, 'rrf': 5, 'cross_encoder': 11}

Scores: {'rrf': 0.11805555555555555, 'cross_encoder': 0.30997371673583984}

Gap to top 5: 1.8787548542022705

Title: T50 — Total temperature at LPT outlet

# T50 — Total temperature at LPT outlet

Original table terminology: Total temperature at LPT outlet. Unit: °R. Associated knowledge: LPT. Interpretation: downstream thermal state; not turbine inlet temperature.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

#### Retrieved top 5

**Rank 1 — Thermodynamic relationship between HPC outlet and LPT outlet temperatures — NON-ANNOTATED**

Chunk ID: 1bc037985254e971c0174b381dcd7f13ca36461a57d05cc2c4a1fe7032bc60d6

Ranks: {'vector': 7, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.1497326203208556, 'cross_encoder': 4.441587448120117}

Title: Thermodynamic relationship between HPC outlet and LPT outlet temperatures

# Thermodynamic relationship between HPC outlet and LPT outlet temperatures

T30 measures the total temperature at the high-pressure compressor outlet. T50 measures the total temperature at the low-pressure turbine outlet.

Between these stations, the working fluid passes through the combustion chamber, high-pressure turbine and low-pressure turbine.

The combustion chamber increases total enthalpy through fuel energy addition. The turbines subsequently decrease total enthalpy by extracting mechanical work.

For a simplified core flow without cooling injection or additional bleed:

ht50 = ht4 - w_HPT - w_LPT

where ht4 is the combustor outlet total enthalpy.

The simplified combustor energy balance gives:

ht4 = (ht30 + eta_b × f × LHV)/(1 + f)

Combining these relationships gives:

**Rank 2 — Thermodynamic cycle of a turbofan engine — NON-ANNOTATED**

Chunk ID: e280785f22b2f03fe34dcf947557b9ad07b83eb5fa67fbcce6b6a85e404603ef

Ranks: {'vector': 9, 'bm25': 2, 'rrf': 2, 'cross_encoder': 2}

Scores: {'rrf': 0.13596491228070173, 'cross_encoder': 3.1646008491516113}

Title: Thermodynamic cycle of a turbofan engine

However, no universal ordering between T30 and T50 can be established because combustion adds energy between these measurement stations, while the turbines subsequently extract energy.

Spatial temperature differences between engine stations must not be confused with temporal temperature variations across operating cycles.

**Rank 3 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: a36218933a0d53b7ee2d36976c2c2be18d4874cf0c9f17a363629a3bf058f2e5

Ranks: {'vector': 1, 'bm25': None, 'rrf': 9, 'cross_encoder': 3}

Scores: {'rrf': 0.09090909090909091, 'cross_encoder': 2.6629974842071533}

Title: Turbine performance maps and HPT–LPT coupling

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

A variation in T50 cannot be uniquely attributed to one turbine because intermediate turbine temperatures and pressures are not directly available in the standard dataset.

For a simplified uncooled flow without interstage combustion, ht50 = ht_HPT_in - w_HPT - w_LPT. See EQ-TURB for expansion equations.

**Rank 4 — Turbine expansion, work and efficiency — NON-ANNOTATED**

Chunk ID: 1c1ab878e20bf0ca3db30c62b36b690e918a6349be7b2260ad61d2b63635f974

Ranks: {'vector': 2, 'bm25': 22, 'rrf': 7, 'cross_encoder': 4}

Scores: {'rrf': 0.11458333333333333, 'cross_encoder': 2.4374704360961914}

Title: Turbine expansion, work and efficiency

The actual outlet total temperature is therefore:

Tt_out = Tt_in × [1 - eta_t × (1 - (Pt_out/Pt_in)^((gamma - 1)/gamma))]

At fixed turbine inlet temperature and pressure ratio, decreasing turbine efficiency reduces the extracted specific work and increases the outlet total temperature.

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

T50 measures the LPT outlet total temperature.

T50 alone cannot determine turbine work or turbine efficiency because the corresponding turbine inlet temperature and pressure ratio are required.

Cooling flows such as W31 and W32 introduce additional mass and enthalpy terms, limiting the direct applicability of the uncooled turbine model.

## Polytropic efficiency

**Rank 5 — Low-pressure turbine (LPT) — turbine basse pression — NON-ANNOTATED**

Chunk ID: 858ce0a5eeefd68e9b342e28beecf9e3f66993e6cbf675be766dc1994746fd6b

Ranks: {'vector': 5, 'bm25': 7, 'rrf': 3, 'cross_encoder': 5}

Scores: {'rrf': 0.12549019607843137, 'cross_encoder': 2.1887285709381104}

Title: Low-pressure turbine (LPT) — turbine basse pression

# Low-pressure turbine (LPT) — turbine basse pression

The LPT supplies mechanical work to the fan and LPC in the conventional two-spool model. T50 is total temperature at LPT outlet; W32 is LPT coolant bleed. T50 is downstream of combustion and turbine expansion, so its trend depends on upstream gas temperature, expansion, flow, cooling and operating point. It does not isolate LPT efficiency. See REL-LP and EQ-TURB.

---

## Q005 — What is the difference between Nc and NRc?

Category: sensor_definitions
Difficulty: simple
Candidates: 47

### RRF

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Nc — Physical core speed**

Chunk ID: ed04a8348c6e6473ef7e45b828c8315d18f2cb4537c3bd9bc34b12b13ba0212e

Ranks: {'vector': 3, 'bm25': None, 'rrf': 11, 'cross_encoder': 8}

Scores: {'rrf': 0.07692307692307693, 'cross_encoder': -2.2490763664245605}

Gap to top 5: 0.04255744255744255

Title: Nc — Physical core speed

# Nc — Physical core speed

Original table terminology: Physical core speed. Unit: rpm. Associated knowledge: HPC. Interpretation: core speed; exact spool mapping requires documentation.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

#### Retrieved top 5

**Rank 1 — Corrected rotational speed and mass flow — NON-ANNOTATED**

Chunk ID: a4c549d8e1a8626b12778a6be01e2e7b9326a01db40f3b578a1250a3cd6adf6e

Ranks: {'vector': 1, 'bm25': 5, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.1575757575757576, 'cross_encoder': 5.13444709777832}

Title: Corrected rotational speed and mass flow

Nf and Nc represent physical fan and core rotational speeds in C-MAPSS. NRf and NRc represent their corrected counterparts.

The exact inlet station, reference values and normalization conventions used by C-MAPSS must be verified before reconstructing NRf or NRc from the available measurements.

Corrected quantities are not necessarily percentages of maximum rotational speed.

At fixed inlet temperature, actual and corrected speeds are proportional. Differences in trends may reflect thermal operating conditions rather than degradation.

**Rank 2 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: e149335a31088064309db71901677858aa46223b51f0d962779bd27a54e00056

Ranks: {'vector': 7, 'bm25': 2, 'rrf': 2, 'cross_encoder': 6}

Scores: {'rrf': 0.14215686274509803, 'cross_encoder': -1.6050196886062622}

Title: HPC–HPT interaction — high-pressure spool power balance

The rotational acceleration of the high-pressure spool depends on the difference between turbine driving torque and compressor resisting torque:

J * d(omega)/dt = torque_HPT - torque_HPC - torque_losses

An increase in Nc indicates a positive net accelerating torque over the corresponding physical time interval.

Changes in core speed influence the compressor operating point and can modify pressure ratio, airflow and temperature rise.

However, compressor pressure and temperature are not determined by rotational speed alone. They also depend on corrected airflow, inlet conditions, component health and engine control.

A correlation between Nc and P30 does not establish a unique causal direction.

## High-pressure shaft energy balance

**Rank 3 — NRc — Corrected core speed — EXPECTED**

Chunk ID: efa7812b4920688b706518a6f65d9e29394c4669bd8f3a6f885e4a817d7f1ce9

Ranks: {'vector': 2, 'bm25': 12, 'rrf': 3, 'cross_encoder': 10}

Scores: {'rrf': 0.12878787878787878, 'cross_encoder': -2.663897752761841}

Title: NRc — Corrected core speed

# NRc — Corrected core speed

Original table terminology: Corrected core speed. Unit: rpm. Associated knowledge: HPC. Interpretation: correction reference and equation not supplied.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

**Rank 4 — Compressor operating maps and operating conditions — NON-ANNOTATED**

Chunk ID: 8773f5aba19cbfd438d4accea8fc43c913f4b5d5496582681650d4ce601343d5

Ranks: {'vector': 5, 'bm25': 8, 'rrf': 4, 'cross_encoder': 11}

Scores: {'rrf': 0.12222222222222222, 'cross_encoder': -3.2521440982818604}

Title: Compressor operating maps and operating conditions

Therefore, constant corrected speed does not imply constant pressure ratio, temperature rise, efficiency or specific work.

Similarly, an increase in corrected speed does not establish a unique increase in outlet pressure without information about the corresponding operating point.

For the HPC, interpreting relationships between NRc, P30 and T30 requires knowledge of inlet conditions, corrected airflow and compressor performance characteristics.

**Rank 5 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: b93834489c0110ef2f5dedf0583cfabce386f7c5ac93865ab6b4cb57d36945e4

Ranks: {'vector': 25, 'bm25': 1, 'rrf': 5, 'cross_encoder': 9}

Scores: {'rrf': 0.11948051948051948, 'cross_encoder': -2.2802958488464355}

Title: HPC–HPT interaction — high-pressure spool power balance

# HPC–HPT interaction — high-pressure spool power balance

Documented coupling — Cihangir et al. use a high-pressure spool power balance to calculate turbine outlet conditions in a parametric turbofan cycle (S05, PDF p.4, §3.6, Eq.11). The HPT drives the HPC; the balance includes shaft mechanical efficiency. This is an equilibrium relationship, not a prediction of core speed Nc during a transient. See REL-DYN-TORQUE for the documented transient mechanism.

## Core speed and high-pressure spool dynamics

**Related sensors:** Nc, NRc, T24, T30, P30, Ps30, farB.

The HPT and HPC are mechanically coupled through the high-pressure shaft.

The rotational acceleration of the high-pressure spool depends on the difference between turbine driving torque and compressor resisting torque:

### CROSS_ENCODER

Recall@5: 0.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Nc — Physical core speed**

Chunk ID: ed04a8348c6e6473ef7e45b828c8315d18f2cb4537c3bd9bc34b12b13ba0212e

Ranks: {'vector': 3, 'bm25': None, 'rrf': 11, 'cross_encoder': 8}

Scores: {'rrf': 0.07692307692307693, 'cross_encoder': -2.2490763664245605}

Gap to top 5: 0.9721994400024414

Title: Nc — Physical core speed

# Nc — Physical core speed

Original table terminology: Physical core speed. Unit: rpm. Associated knowledge: HPC. Interpretation: core speed; exact spool mapping requires documentation.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

**NRc — Corrected core speed**

Chunk ID: efa7812b4920688b706518a6f65d9e29394c4669bd8f3a6f885e4a817d7f1ce9

Ranks: {'vector': 2, 'bm25': 12, 'rrf': 3, 'cross_encoder': 10}

Scores: {'rrf': 0.12878787878787878, 'cross_encoder': -2.663897752761841}

Gap to top 5: 1.3870208263397217

Title: NRc — Corrected core speed

# NRc — Corrected core speed

Original table terminology: Corrected core speed. Unit: rpm. Associated knowledge: HPC. Interpretation: correction reference and equation not supplied.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

#### Retrieved top 5

**Rank 1 — Corrected rotational speed and mass flow — NON-ANNOTATED**

Chunk ID: a4c549d8e1a8626b12778a6be01e2e7b9326a01db40f3b578a1250a3cd6adf6e

Ranks: {'vector': 1, 'bm25': 5, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.1575757575757576, 'cross_encoder': 5.13444709777832}

Title: Corrected rotational speed and mass flow

Nf and Nc represent physical fan and core rotational speeds in C-MAPSS. NRf and NRc represent their corrected counterparts.

The exact inlet station, reference values and normalization conventions used by C-MAPSS must be verified before reconstructing NRf or NRc from the available measurements.

Corrected quantities are not necessarily percentages of maximum rotational speed.

At fixed inlet temperature, actual and corrected speeds are proportional. Differences in trends may reflect thermal operating conditions rather than degradation.

**Rank 2 — Corrected rotational speed and mass flow — NON-ANNOTATED**

Chunk ID: ec48b00f7c14fc2eab42e33792349e92ae73d350ef8cea16c7a4e9ef14354540

Ranks: {'vector': 12, 'bm25': 6, 'rrf': 8, 'cross_encoder': 2}

Scores: {'rrf': 0.10795454545454546, 'cross_encoder': 0.9081490635871887}

Title: Corrected rotational speed and mass flow

At constant physical rotational speed, increasing inlet total temperature decreases corrected rotational speed.

At constant physical mass flow and inlet pressure, increasing inlet total temperature increases corrected mass flow.

At constant physical mass flow and inlet temperature, increasing inlet total pressure decreases corrected mass flow.

Corrected rotational speed is related to blade circumferential velocity relative to the speed of sound.

Corrected mass flow is related to the aerodynamic flow conditions at the component inlet.

Nf and Nc represent physical fan and core rotational speeds in C-MAPSS. NRf and NRc represent their corrected counterparts.

**Rank 3 — Compressor operating maps and operating conditions — NON-ANNOTATED**

Chunk ID: 3c0e7da57789a186cae5b4e1add24be48551799b571803db46e24c9b09f2b5a2

Ranks: {'vector': 6, 'bm25': 11, 'rrf': 7, 'cross_encoder': 3}

Scores: {'rrf': 0.11011904761904762, 'cross_encoder': 0.20932847261428833}

Title: Compressor operating maps and operating conditions

At a given rotational speed, different mass flow rates can correspond to different pressure ratios and efficiencies.

Therefore, rotational speed alone does not uniquely determine compressor outlet pressure or temperature.

Variable stator vanes and compressor bleed valves modify airflow conditions and compressor operating characteristics, particularly during off-design operation.

Nc and NRc provide information about core shaft speed. Nf and NRf provide information about fan or low-pressure shaft speed.

P30 and T30 describe HPC outlet thermodynamic conditions, but they are insufficient to locate an exact HPC operating point without additional information such as inlet pressure, corrected airflow and the appropriate compressor map.

**Rank 4 — High-pressure compressor (HPC) — compresseur haute pression — NON-ANNOTATED**

Chunk ID: 91371c0eb5060059b17908b39d233a102ceb42d5f81a0c3f48fc4d21a498d7b3

Ranks: {'vector': 14, 'bm25': 9, 'rrf': 10, 'cross_encoder': 4}

Scores: {'rrf': 0.09429824561403508, 'cross_encoder': -0.23473602533340454}

Title: High-pressure compressor (HPC) — compresseur haute pression

# High-pressure compressor (HPC) — compresseur haute pression

The HPC increases core-flow total pressure before combustion by receiving mechanical work from the high-pressure spool. The associated C-MAPSS outlet variables are T30 (total temperature), P30 (total pressure), Ps30 (static pressure). T24 describes LPC outlet total temperature; Nc and NRc describe core speed and corrected core speed, respectively.

Relevant physical principles: steady-flow energy balance, compressible flow, isentropic and polytropic compression, shaft power balance. See EQ-COMP, EQ-TOTAL, EQ-COMP, REL-P30-PS30, REL-HP. A rising T30 at unchanged T24 is not a unique signature of HPC degradation. Inlet total pressure, mass flow, operating point and efficiency must be considered.

**Rank 5 — Compression work, shaft power and torque — NON-ANNOTATED**

Chunk ID: 7860866b2ba4673398026ae62b51c4ccde31c9376a44286142d54536fc9b6e10

Ranks: {'vector': 23, 'bm25': 18, 'rrf': 15, 'cross_encoder': 5}

Scores: {'rrf': 0.06601731601731602, 'cross_encoder': -1.2768769264221191}

Title: Compression work, shaft power and torque

specific_work is proportional to N²

For constant specific heat:

Tt_out - Tt_in = specific_work/cp

An increase in rotational speed can therefore increase compressor temperature rise and pressure ratio when comparable aerodynamic conditions and efficiencies are maintained.

However, the work coefficient depends on airflow, blade geometry, incidence and operating point. The quadratic speed relationship is not a universal law for arbitrary operating conditions.

For C-MAPSS, T30 - T24 provides an approximate indicator of HPC specific compression work, while Nc describes core rotational speed.

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

---

## Q006 — What is the difference between Nf and NRf?

Category: sensor_definitions
Difficulty: simple
Candidates: 47

### RRF

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Nf — Physical fan speed**

Chunk ID: c4a9b267aaa3f67eb46deb3210ff6259d5d633f6c5db14320bb7d39a351fe40c

Ranks: {'vector': 5, 'bm25': None, 'rrf': 15, 'cross_encoder': 5}

Scores: {'rrf': 0.06666666666666667, 'cross_encoder': 1.5289912223815918}

Gap to top 5: 0.05025641025641027

Title: Nf — Physical fan speed

# Nf — Physical fan speed

Original table terminology: Physical fan speed. Unit: rpm. Associated knowledge: FAN. Interpretation: actual rotational speed; FAN.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

#### Retrieved top 5

**Rank 1 — Corrected rotational speed and mass flow — NON-ANNOTATED**

Chunk ID: a4c549d8e1a8626b12778a6be01e2e7b9326a01db40f3b578a1250a3cd6adf6e

Ranks: {'vector': 1, 'bm25': 4, 'rrf': 1, 'cross_encoder': 2}

Scores: {'rrf': 0.16233766233766234, 'cross_encoder': 4.494383811950684}

Title: Corrected rotational speed and mass flow

Nf and Nc represent physical fan and core rotational speeds in C-MAPSS. NRf and NRc represent their corrected counterparts.

The exact inlet station, reference values and normalization conventions used by C-MAPSS must be verified before reconstructing NRf or NRc from the available measurements.

Corrected quantities are not necessarily percentages of maximum rotational speed.

At fixed inlet temperature, actual and corrected speeds are proportional. Differences in trends may reflect thermal operating conditions rather than degradation.

**Rank 2 — Fan — operation and tip speed — NON-ANNOTATED**

Chunk ID: 5aa47a0d1fcc0fa1ecd26298c867def60e2b4d3222520fd050559a6a119add15

Ranks: {'vector': 9, 'bm25': 2, 'rrf': 2, 'cross_encoder': 9}

Scores: {'rrf': 0.13596491228070173, 'cross_encoder': -0.41595521569252014}

Title: Fan — operation and tip speed

# Fan — operation and tip speed

The fan transfers mechanical work to the air. Bypass ratio (BPR) is the bypass mass flow divided by core mass flow. Fan pressure ratio is a total-pressure ratio across the fan. In a conventional two-spool architecture, the low-pressure turbine drives the fan and LPC; a geared configuration permits different rotational speeds.

C-MAPSS candidate variables: Nf, NRf, Nf_dmd, PCNfR_dmd, T2, P2, P15, BPR. P15 is bypass-duct total pressure, not necessarily the exact fan exit station. A change in Nf does not determine BPR or thrust without operating conditions and component maps. See REL-LP.

## Fan geometry and speed

**Rank 3 — Desired fan speed, measured fan speed and fuel flow — NON-ANNOTATED**

Chunk ID: 857db4719e43031e37d778be01d78e812a3405b21b4495a221f92d5cd1a3fdfd

Ranks: {'vector': 3, 'bm25': 7, 'rrf': 3, 'cross_encoder': 1}

Scores: {'rrf': 0.13574660633484165, 'cross_encoder': 4.878749847412109}

Title: Desired fan speed, measured fan speed and fuel flow

Nf_dmd represents a fan rotational speed demand, whereas Nf represents actual fan rotational speed.

When both quantities use compatible units and definitions, the tracking error can be expressed as:

speed_error = Nf_dmd - Nf

A positive error indicates that actual fan speed is below the demanded value.

A temporary tracking error may occur during acceleration because shaft inertia prevents an instantaneous response.

Persistent tracking errors may be associated with control limitations, actuator behavior, component performance or measurement errors.

PCNfR_dmd represents a corrected fan speed demand. Its exact scaling and correction convention must be established before comparing it directly with NRf.

A tracking error alone is not sufficient to diagnose a control system fault.

**Rank 4 — NRf — Corrected fan speed — EXPECTED**

Chunk ID: 89c89e01ed915c47737e83f70f839945dd7a41e5765902c58e384587d0276072

Ranks: {'vector': 2, 'bm25': 15, 'rrf': 4, 'cross_encoder': 7}

Scores: {'rrf': 0.12333333333333332, 'cross_encoder': 0.7059617042541504}

Title: NRf — Corrected fan speed

# NRf — Corrected fan speed

Original table terminology: Corrected fan speed. Unit: rpm. Associated knowledge: FAN. Interpretation: correction reference and equation not supplied.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

## Physical context

See EQ-CORRECTED-PARAMETERS for correction equations and assumptions.

**Rank 5 — Desired fan speed, measured fan speed and fuel flow — NON-ANNOTATED**

Chunk ID: 29625235a6f718861131b39da81bfc4d33518071c6c981773181ffd8cde8e859

Ranks: {'vector': 15, 'bm25': 3, 'rrf': 5, 'cross_encoder': 4}

Scores: {'rrf': 0.11692307692307694, 'cross_encoder': 2.6465256214141846}

Title: Desired fan speed, measured fan speed and fuel flow

# Desired fan speed, measured fan speed and fuel flow

In the default closed-loop C-MAPSS v2 model, throttle input is converted to desired fan speed. The scheduled fan-speed controller compares desired and measured speed to calculate a fuel-flow adjustment. This is the documented simulator control architecture, not proof that the dataset exposes the complete controller state or a fixed response delay.

Source: S18 — §2.0, printed p.3 — https://ntrs.nasa.gov/api/citations/20120003211/downloads/20120003211.pdf#page=9


## Fan speed demand and tracking error

**Related sensors:** Nf, Nf_dmd, NRf, PCNfR_dmd, Phi.

Nf_dmd represents a fan rotational speed demand, whereas Nf represents actual fan rotational speed.

### CROSS_ENCODER

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**NRf — Corrected fan speed**

Chunk ID: 89c89e01ed915c47737e83f70f839945dd7a41e5765902c58e384587d0276072

Ranks: {'vector': 2, 'bm25': 15, 'rrf': 4, 'cross_encoder': 7}

Scores: {'rrf': 0.12333333333333332, 'cross_encoder': 0.7059617042541504}

Gap to top 5: 0.8230295181274414

Title: NRf — Corrected fan speed

# NRf — Corrected fan speed

Original table terminology: Corrected fan speed. Unit: rpm. Associated knowledge: FAN. Interpretation: correction reference and equation not supplied.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

## Physical context

See EQ-CORRECTED-PARAMETERS for correction equations and assumptions.

#### Retrieved top 5

**Rank 1 — Desired fan speed, measured fan speed and fuel flow — NON-ANNOTATED**

Chunk ID: 857db4719e43031e37d778be01d78e812a3405b21b4495a221f92d5cd1a3fdfd

Ranks: {'vector': 3, 'bm25': 7, 'rrf': 3, 'cross_encoder': 1}

Scores: {'rrf': 0.13574660633484165, 'cross_encoder': 4.878749847412109}

Title: Desired fan speed, measured fan speed and fuel flow

Nf_dmd represents a fan rotational speed demand, whereas Nf represents actual fan rotational speed.

When both quantities use compatible units and definitions, the tracking error can be expressed as:

speed_error = Nf_dmd - Nf

A positive error indicates that actual fan speed is below the demanded value.

A temporary tracking error may occur during acceleration because shaft inertia prevents an instantaneous response.

Persistent tracking errors may be associated with control limitations, actuator behavior, component performance or measurement errors.

PCNfR_dmd represents a corrected fan speed demand. Its exact scaling and correction convention must be established before comparing it directly with NRf.

A tracking error alone is not sufficient to diagnose a control system fault.

**Rank 2 — Corrected rotational speed and mass flow — NON-ANNOTATED**

Chunk ID: a4c549d8e1a8626b12778a6be01e2e7b9326a01db40f3b578a1250a3cd6adf6e

Ranks: {'vector': 1, 'bm25': 4, 'rrf': 1, 'cross_encoder': 2}

Scores: {'rrf': 0.16233766233766234, 'cross_encoder': 4.494383811950684}

Title: Corrected rotational speed and mass flow

Nf and Nc represent physical fan and core rotational speeds in C-MAPSS. NRf and NRc represent their corrected counterparts.

The exact inlet station, reference values and normalization conventions used by C-MAPSS must be verified before reconstructing NRf or NRc from the available measurements.

Corrected quantities are not necessarily percentages of maximum rotational speed.

At fixed inlet temperature, actual and corrected speeds are proportional. Differences in trends may reflect thermal operating conditions rather than degradation.

**Rank 3 — Compression work, shaft power and torque — NON-ANNOTATED**

Chunk ID: 8c0966d552d461b9ab152fcccd1f4546a0125c26641dc1065966eeaaafe9e3e6

Ranks: {'vector': 4, 'bm25': None, 'rrf': 14, 'cross_encoder': 3}

Scores: {'rrf': 0.07142857142857142, 'cross_encoder': 4.229577541351318}

Title: Compression work, shaft power and torque

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

Neither rotational speed nor temperature rise alone determines shaft torque or total shaft power.

**Rank 4 — Desired fan speed, measured fan speed and fuel flow — NON-ANNOTATED**

Chunk ID: 29625235a6f718861131b39da81bfc4d33518071c6c981773181ffd8cde8e859

Ranks: {'vector': 15, 'bm25': 3, 'rrf': 5, 'cross_encoder': 4}

Scores: {'rrf': 0.11692307692307694, 'cross_encoder': 2.6465256214141846}

Title: Desired fan speed, measured fan speed and fuel flow

# Desired fan speed, measured fan speed and fuel flow

In the default closed-loop C-MAPSS v2 model, throttle input is converted to desired fan speed. The scheduled fan-speed controller compares desired and measured speed to calculate a fuel-flow adjustment. This is the documented simulator control architecture, not proof that the dataset exposes the complete controller state or a fixed response delay.

Source: S18 — §2.0, printed p.3 — https://ntrs.nasa.gov/api/citations/20120003211/downloads/20120003211.pdf#page=9


## Fan speed demand and tracking error

**Related sensors:** Nf, Nf_dmd, NRf, PCNfR_dmd, Phi.

Nf_dmd represents a fan rotational speed demand, whereas Nf represents actual fan rotational speed.

**Rank 5 — Nf — Physical fan speed — EXPECTED**

Chunk ID: c4a9b267aaa3f67eb46deb3210ff6259d5d633f6c5db14320bb7d39a351fe40c

Ranks: {'vector': 5, 'bm25': None, 'rrf': 15, 'cross_encoder': 5}

Scores: {'rrf': 0.06666666666666667, 'cross_encoder': 1.5289912223815918}

Title: Nf — Physical fan speed

# Nf — Physical fan speed

Original table terminology: Physical fan speed. Unit: rpm. Associated knowledge: FAN. Interpretation: actual rotational speed; FAN.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

---

## Q016 — Why does a turbofan divide incoming air into two streams?

Category: component_operation
Difficulty: simple
Candidates: 39

### RRF

Recall@5: 66.67%
Candidate recall: 100.00%

#### Expected chunks missed

**Fan — operation and tip speed**

Chunk ID: 5aa47a0d1fcc0fa1ecd26298c867def60e2b4d3222520fd050559a6a119add15

Ranks: {'vector': 9, 'bm25': 11, 'rrf': 8, 'cross_encoder': 20}

Scores: {'rrf': 0.10025062656641603, 'cross_encoder': -9.966718673706055}

Gap to top 5: 0.025239569512015336

Title: Fan — operation and tip speed

# Fan — operation and tip speed

The fan transfers mechanical work to the air. Bypass ratio (BPR) is the bypass mass flow divided by core mass flow. Fan pressure ratio is a total-pressure ratio across the fan. In a conventional two-spool architecture, the low-pressure turbine drives the fan and LPC; a geared configuration permits different rotational speeds.

C-MAPSS candidate variables: Nf, NRf, Nf_dmd, PCNfR_dmd, T2, P2, P15, BPR. P15 is bypass-duct total pressure, not necessarily the exact fan exit station. A change in Nf does not determine BPR or thrust without operating conditions and component maps. See REL-LP.

## Fan geometry and speed

#### Retrieved top 5

**Rank 1 — Turbofan architecture — turboréacteur double flux — EXPECTED**

Chunk ID: 07299d80aacbafb4268e418f7e30b661136d299d826be935add06f9e5eec7ba2

Ranks: {'vector': 1, 'bm25': 3, 'rrf': 1, 'cross_encoder': 3}

Scores: {'rrf': 0.16783216783216784, 'cross_encoder': -0.041727352887392044}

Title: Turbofan architecture — turboréacteur double flux

# Turbofan architecture — turboréacteur double flux

A turbofan engine uses a ducted fan driven by a gas turbine. The core stream passes through compression, combustion and turbine expansion; the bypass stream avoids the hot core. In a separate-flow turbofan, cold-stream thrust and hot-stream thrust contribute to total thrust. Mixed-flow configurations combine streams before exhaust.

The number of spools and the presence of a gearbox depend on engine architecture. Do not equate turbojet, turbofan, turboprop or automotive turbocharger. The NASA ITB model includes an additional interstage turbine burner, not established for C-MAPSS.

**Rank 2 — Bypass ratio and turbofan mass flow balance — NON-ANNOTATED**

Chunk ID: 99b1ad3493211c70ec4ec6c6675bdcd7aae6f23fb2bb2277d079bf134f58e6fb

Ranks: {'vector': 2, 'bm25': 6, 'rrf': 2, 'cross_encoder': 1}

Scores: {'rrf': 0.14583333333333331, 'cross_encoder': 2.499185085296631}

Title: Bypass ratio and turbofan mass flow balance

# Bypass ratio and turbofan mass flow balance

The airflow entering a turbofan is divided into a core stream and a bypass stream.

At the flow separation station, neglecting additional extraction and leakage:

mass_flow_total = mass_flow_core + mass_flow_bypass

The bypass ratio is defined as:

BPR = mass_flow_bypass/mass_flow_core

Combining these equations gives:

mass_flow_total = mass_flow_core × (1 + BPR)

The bypass fraction of the total inlet airflow is:

bypass_fraction = BPR/(1 + BPR)

The core fraction is:

core_fraction = 1/(1 + BPR)

These fractions can be calculated from the BPR measurement without knowing the absolute mass flow rate.

Absolute core and bypass mass flow rates require at least one additional independent airflow measurement.

**Rank 3 — Thermodynamic cycle of a turbofan engine — NON-ANNOTATED**

Chunk ID: 44d414459f187f057d3f5e3f65510b2e1039912c527c0e25b856b40c036a50a7

Ranks: {'vector': 6, 'bm25': 2, 'rrf': 3, 'cross_encoder': 5}

Scores: {'rrf': 0.14583333333333331, 'cross_encoder': -1.1217501163482666}

Title: Thermodynamic cycle of a turbofan engine

# Thermodynamic cycle of a turbofan engine

A turbofan engine operates according to an open gas turbine cycle based on the Brayton cycle. The working fluid undergoes successive compression, combustion and expansion processes.

In the core flow path, the fan and low-pressure compressor increase the total enthalpy of the incoming air. The high-pressure compressor further increases its total pressure and total temperature. Fuel combustion increases the total enthalpy of the working fluid. The high-pressure and low-pressure turbines extract mechanical energy from the hot gases to drive the compressors and fan.

**Rank 4 — Bypass ratio and turbofan mass flow balance — EXPECTED**

Chunk ID: 66577bf387ab8d47e54e23210dbb3482eb6d9cc9ca1188aa73ee4052e6bfc334

Ranks: {'vector': 3, 'bm25': 5, 'rrf': 4, 'cross_encoder': 2}

Scores: {'rrf': 0.14358974358974358, 'cross_encoder': 1.1929619312286377}

Title: Bypass ratio and turbofan mass flow balance

Absolute core and bypass mass flow rates require at least one additional independent airflow measurement.

The bypass ratio also affects the fan power requirement because the fan processes both core and bypass airflow.

For a separate-flow turbofan, thrust is generated by both streams. In a simplified momentum-based model neglecting fuel mass and pressure thrust:

F ≈ mass_flow_bypass × (V_bypass - V0)
+ mass_flow_core × (V_core - V0)

P15 measures bypass duct total pressure and does not directly measure bypass mass flow.

BPR alone cannot determine thrust, absolute airflow or fuel consumption.

**Rank 5 — Mass flow rate and conservation of mass — NON-ANNOTATED**

Chunk ID: ba8c857696ea3c247e0733ef3287d378f2c8117b0e66cde2127f33a7d14fb2bf

Ranks: {'vector': 5, 'bm25': 7, 'rrf': 5, 'cross_encoder': 4}

Scores: {'rrf': 0.12549019607843137, 'cross_encoder': -0.9802790880203247}

Title: Mass flow rate and conservation of mass

These are conditional relationships. Pressure, temperature, density and velocity generally vary simultaneously during engine operation.

The conservation of mass for a control volume is:

dm/dt = sum(mass_flow_in) - sum(mass_flow_out)

Under steady-state conditions, total incoming mass flow equals total outgoing mass flow.

In a turbofan, mass conservation must account for core airflow, bypass airflow, fuel addition, compressor bleed extraction and turbine cooling injection.

Mass flow is not mechanical work. Specific work is energy transferred per unit mass, while power is the rate of energy transfer.

### CROSS_ENCODER

Recall@5: 66.67%
Candidate recall: 100.00%

#### Expected chunks missed

**Fan — operation and tip speed**

Chunk ID: 5aa47a0d1fcc0fa1ecd26298c867def60e2b4d3222520fd050559a6a119add15

Ranks: {'vector': 9, 'bm25': 11, 'rrf': 8, 'cross_encoder': 20}

Scores: {'rrf': 0.10025062656641603, 'cross_encoder': -9.966718673706055}

Gap to top 5: 8.844968557357788

Title: Fan — operation and tip speed

# Fan — operation and tip speed

The fan transfers mechanical work to the air. Bypass ratio (BPR) is the bypass mass flow divided by core mass flow. Fan pressure ratio is a total-pressure ratio across the fan. In a conventional two-spool architecture, the low-pressure turbine drives the fan and LPC; a geared configuration permits different rotational speeds.

C-MAPSS candidate variables: Nf, NRf, Nf_dmd, PCNfR_dmd, T2, P2, P15, BPR. P15 is bypass-duct total pressure, not necessarily the exact fan exit station. A change in Nf does not determine BPR or thrust without operating conditions and component maps. See REL-LP.

## Fan geometry and speed

#### Retrieved top 5

**Rank 1 — Bypass ratio and turbofan mass flow balance — NON-ANNOTATED**

Chunk ID: 99b1ad3493211c70ec4ec6c6675bdcd7aae6f23fb2bb2277d079bf134f58e6fb

Ranks: {'vector': 2, 'bm25': 6, 'rrf': 2, 'cross_encoder': 1}

Scores: {'rrf': 0.14583333333333331, 'cross_encoder': 2.499185085296631}

Title: Bypass ratio and turbofan mass flow balance

# Bypass ratio and turbofan mass flow balance

The airflow entering a turbofan is divided into a core stream and a bypass stream.

At the flow separation station, neglecting additional extraction and leakage:

mass_flow_total = mass_flow_core + mass_flow_bypass

The bypass ratio is defined as:

BPR = mass_flow_bypass/mass_flow_core

Combining these equations gives:

mass_flow_total = mass_flow_core × (1 + BPR)

The bypass fraction of the total inlet airflow is:

bypass_fraction = BPR/(1 + BPR)

The core fraction is:

core_fraction = 1/(1 + BPR)

These fractions can be calculated from the BPR measurement without knowing the absolute mass flow rate.

Absolute core and bypass mass flow rates require at least one additional independent airflow measurement.

**Rank 2 — Bypass ratio and turbofan mass flow balance — EXPECTED**

Chunk ID: 66577bf387ab8d47e54e23210dbb3482eb6d9cc9ca1188aa73ee4052e6bfc334

Ranks: {'vector': 3, 'bm25': 5, 'rrf': 4, 'cross_encoder': 2}

Scores: {'rrf': 0.14358974358974358, 'cross_encoder': 1.1929619312286377}

Title: Bypass ratio and turbofan mass flow balance

Absolute core and bypass mass flow rates require at least one additional independent airflow measurement.

The bypass ratio also affects the fan power requirement because the fan processes both core and bypass airflow.

For a separate-flow turbofan, thrust is generated by both streams. In a simplified momentum-based model neglecting fuel mass and pressure thrust:

F ≈ mass_flow_bypass × (V_bypass - V0)
+ mass_flow_core × (V_core - V0)

P15 measures bypass duct total pressure and does not directly measure bypass mass flow.

BPR alone cannot determine thrust, absolute airflow or fuel consumption.

**Rank 3 — Turbofan architecture — turboréacteur double flux — EXPECTED**

Chunk ID: 07299d80aacbafb4268e418f7e30b661136d299d826be935add06f9e5eec7ba2

Ranks: {'vector': 1, 'bm25': 3, 'rrf': 1, 'cross_encoder': 3}

Scores: {'rrf': 0.16783216783216784, 'cross_encoder': -0.041727352887392044}

Title: Turbofan architecture — turboréacteur double flux

# Turbofan architecture — turboréacteur double flux

A turbofan engine uses a ducted fan driven by a gas turbine. The core stream passes through compression, combustion and turbine expansion; the bypass stream avoids the hot core. In a separate-flow turbofan, cold-stream thrust and hot-stream thrust contribute to total thrust. Mixed-flow configurations combine streams before exhaust.

The number of spools and the presence of a gearbox depend on engine architecture. Do not equate turbojet, turbofan, turboprop or automotive turbocharger. The NASA ITB model includes an additional interstage turbine burner, not established for C-MAPSS.

**Rank 4 — Mass flow rate and conservation of mass — NON-ANNOTATED**

Chunk ID: ba8c857696ea3c247e0733ef3287d378f2c8117b0e66cde2127f33a7d14fb2bf

Ranks: {'vector': 5, 'bm25': 7, 'rrf': 5, 'cross_encoder': 4}

Scores: {'rrf': 0.12549019607843137, 'cross_encoder': -0.9802790880203247}

Title: Mass flow rate and conservation of mass

These are conditional relationships. Pressure, temperature, density and velocity generally vary simultaneously during engine operation.

The conservation of mass for a control volume is:

dm/dt = sum(mass_flow_in) - sum(mass_flow_out)

Under steady-state conditions, total incoming mass flow equals total outgoing mass flow.

In a turbofan, mass conservation must account for core airflow, bypass airflow, fuel addition, compressor bleed extraction and turbine cooling injection.

Mass flow is not mechanical work. Specific work is energy transferred per unit mass, while power is the rate of energy transfer.

**Rank 5 — Thermodynamic cycle of a turbofan engine — NON-ANNOTATED**

Chunk ID: 44d414459f187f057d3f5e3f65510b2e1039912c527c0e25b856b40c036a50a7

Ranks: {'vector': 6, 'bm25': 2, 'rrf': 3, 'cross_encoder': 5}

Scores: {'rrf': 0.14583333333333331, 'cross_encoder': -1.1217501163482666}

Title: Thermodynamic cycle of a turbofan engine

# Thermodynamic cycle of a turbofan engine

A turbofan engine operates according to an open gas turbine cycle based on the Brayton cycle. The working fluid undergoes successive compression, combustion and expansion processes.

In the core flow path, the fan and low-pressure compressor increase the total enthalpy of the incoming air. The high-pressure compressor further increases its total pressure and total temperature. Fuel combustion increases the total enthalpy of the working fluid. The high-pressure and low-pressure turbines extract mechanical energy from the hot gases to drive the compressors and fan.

---

## Q026 — Why is T30 generally higher than T24 during compression?

Category: physical_relationships
Difficulty: simple
Candidates: 43

### RRF

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Compression work, shaft power and torque**

Chunk ID: 143eb64e378424f85d45f0c6e9b5557ffef545b95fa7090a0a560caf7ba8256e

Ranks: {'vector': 29, 'bm25': 10, 'rrf': 15, 'cross_encoder': 19}

Scores: {'rrf': 0.07564102564102565, 'cross_encoder': -2.9551548957824707}

Gap to top 5: 0.045571095571095566

Title: Compression work, shaft power and torque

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

#### Retrieved top 5

**Rank 1 — Low-pressure and overall core compression — NON-ANNOTATED**

Chunk ID: 5d54eef2ca51364e4a31b87227f095de2e6cf537f45c909b6ac7e00f8ef312c5

Ranks: {'vector': 2, 'bm25': 5, 'rrf': 1, 'cross_encoder': 8}

Scores: {'rrf': 0.15, 'cross_encoder': 1.852049469947815}

Title: Low-pressure and overall core compression

delta_h_HPC = cp × (T30 - T24)

The low-pressure core compression contribution is:

delta_h_LP = cp × (T24 - T2)

For successive compatible total pressure stations, the overall pressure ratio is the product of the individual component pressure ratios.

If P2 is confirmed to represent the total pressure at the fan inlet, P30/P2 can be used as an overall core compression pressure ratio between these measurement stations.

It must not be interpreted as the isolated HPC pressure ratio.

A constant T2 does not require T30 to remain constant. T30 also depends on the temperature rise produced by the successive compression stages, their pressure ratios and their efficiencies.

**Rank 2 — Low-pressure and overall core compression — NON-ANNOTATED**

Chunk ID: da7c77dd8c2cf9e58d25ddbe4d9e3f1f4d2575118223ed2de2a83689a7186d51

Ranks: {'vector': 10, 'bm25': 3, 'rrf': 2, 'cross_encoder': 6}

Scores: {'rrf': 0.12692307692307692, 'cross_encoder': 2.3990767002105713}

Title: Low-pressure and overall core compression

# Low-pressure and overall core compression

The overall core compression process includes the successive compression processes occurring between the fan inlet and the high-pressure compressor outlet.

The cumulative total temperature ratio can be decomposed into individual compression temperature ratios:

T30/T2 = (T24/T2) × (T30/T24)

The cumulative temperature increase can also be decomposed:

T30 - T2 = (T24 - T2) + (T30 - T24)

For approximately adiabatic compression and constant specific heat, the overall specific enthalpy increase is:

delta_h_core = cp × (T30 - T2)

The high-pressure compression contribution is:

delta_h_HPC = cp × (T30 - T24)

The low-pressure core compression contribution is:

delta_h_LP = cp × (T24 - T2)

**Rank 3 — High-pressure compressor (HPC) — compresseur haute pression — NON-ANNOTATED**

Chunk ID: 91371c0eb5060059b17908b39d233a102ceb42d5f81a0c3f48fc4d21a498d7b3

Ranks: {'vector': 3, 'bm25': 11, 'rrf': 3, 'cross_encoder': 4}

Scores: {'rrf': 0.12454212454212454, 'cross_encoder': 2.6007182598114014}

Title: High-pressure compressor (HPC) — compresseur haute pression

# High-pressure compressor (HPC) — compresseur haute pression

The HPC increases core-flow total pressure before combustion by receiving mechanical work from the high-pressure spool. The associated C-MAPSS outlet variables are T30 (total temperature), P30 (total pressure), Ps30 (static pressure). T24 describes LPC outlet total temperature; Nc and NRc describe core speed and corrected core speed, respectively.

Relevant physical principles: steady-flow energy balance, compressible flow, isentropic and polytropic compression, shaft power balance. See EQ-COMP, EQ-TOTAL, EQ-COMP, REL-P30-PS30, REL-HP. A rising T30 at unchanged T24 is not a unique signature of HPC degradation. Inlet total pressure, mass flow, operating point and efficiency must be considered.

**Rank 4 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: 002d9dfe5a9462018b604dd6f9f2041624ea2a33705ff968966a6cabd8067ccb

Ranks: {'vector': 1, 'bm25': 20, 'rrf': 4, 'cross_encoder': 7}

Scores: {'rrf': 0.12424242424242424, 'cross_encoder': 1.9180243015289307}

Title: Compressor pressure, temperature and isentropic efficiency

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

**Rank 5 — Thermodynamic cycle of a turbofan engine — EXPECTED**

Chunk ID: 35a63b6406b8328ab4e9c9c0661d181509dcd159a6852ac28bc4eaca56206b74

Ranks: {'vector': 23, 'bm25': 1, 'rrf': 5, 'cross_encoder': 1}

Scores: {'rrf': 0.12121212121212122, 'cross_encoder': 6.056512832641602}

Title: Thermodynamic cycle of a turbofan engine

In the ideal Brayton cycle, compression and expansion are isentropic, while heat addition occurs at constant pressure. In a real engine, compression and expansion involve irreversible losses, and combustion produces a total pressure loss.

In the C-MAPSS sensor nomenclature:

- T2 represents the fan inlet total temperature.
- T24 represents the LPC outlet total temperature.
- T30 represents the HPC outlet total temperature.
- T50 represents the LPT outlet total temperature.

T30 is normally higher than T24 during powered compression. The combustion outlet temperature is higher than the compressor outlet temperature during normal heat addition. The turbine outlet temperature is lower than the turbine inlet temperature during work extraction.

### CROSS_ENCODER

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Compression work, shaft power and torque**

Chunk ID: 143eb64e378424f85d45f0c6e9b5557ffef545b95fa7090a0a560caf7ba8256e

Ranks: {'vector': 29, 'bm25': 10, 'rrf': 15, 'cross_encoder': 19}

Scores: {'rrf': 0.07564102564102565, 'cross_encoder': -2.9551548957824707}

Gap to top 5: 5.464035272598267

Title: Compression work, shaft power and torque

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

#### Retrieved top 5

**Rank 1 — Thermodynamic cycle of a turbofan engine — EXPECTED**

Chunk ID: 35a63b6406b8328ab4e9c9c0661d181509dcd159a6852ac28bc4eaca56206b74

Ranks: {'vector': 23, 'bm25': 1, 'rrf': 5, 'cross_encoder': 1}

Scores: {'rrf': 0.12121212121212122, 'cross_encoder': 6.056512832641602}

Title: Thermodynamic cycle of a turbofan engine

In the ideal Brayton cycle, compression and expansion are isentropic, while heat addition occurs at constant pressure. In a real engine, compression and expansion involve irreversible losses, and combustion produces a total pressure loss.

In the C-MAPSS sensor nomenclature:

- T2 represents the fan inlet total temperature.
- T24 represents the LPC outlet total temperature.
- T30 represents the HPC outlet total temperature.
- T50 represents the LPT outlet total temperature.

T30 is normally higher than T24 during powered compression. The combustion outlet temperature is higher than the compressor outlet temperature during normal heat addition. The turbine outlet temperature is lower than the turbine inlet temperature during work extraction.

**Rank 2 — Sensor trend — linear temporal regression and drift — NON-ANNOTATED**

Chunk ID: 8b7623e55d9013d1501ac1e887c344a9e75d4f7bf37cdb313346f3eb0a0d7794

Ranks: {'vector': None, 'bm25': 2, 'rrf': 14, 'cross_encoder': 2}

Scores: {'rrf': 0.08333333333333333, 'cross_encoder': 4.586254119873047}

Title: Sensor trend — linear temporal regression and drift

A temporal trend describes the evolution of a variable at a given station over successive observations.

For example, T30 being higher than T24 is consistent with normal compression. However, an increasing T30 over successive engine cycles requires a separate explanation.

Changes in operating conditions, component efficiency, airflow, engine control and measurement errors can produce temporal trends.

Steady-state thermodynamic equations provide conditional interpretation mechanisms but do not independently predict the direction of long-term sensor trends.

Sensor trends should be compared under similar operating conditions whenever possible.

**Rank 3 — Compression work, shaft power and torque — NON-ANNOTATED**

Chunk ID: 7860866b2ba4673398026ae62b51c4ccde31c9376a44286142d54536fc9b6e10

Ranks: {'vector': 20, 'bm25': 7, 'rrf': 11, 'cross_encoder': 3}

Scores: {'rrf': 0.09215686274509804, 'cross_encoder': 2.6428327560424805}

Title: Compression work, shaft power and torque

specific_work is proportional to N²

For constant specific heat:

Tt_out - Tt_in = specific_work/cp

An increase in rotational speed can therefore increase compressor temperature rise and pressure ratio when comparable aerodynamic conditions and efficiencies are maintained.

However, the work coefficient depends on airflow, blade geometry, incidence and operating point. The quadratic speed relationship is not a universal law for arbitrary operating conditions.

For C-MAPSS, T30 - T24 provides an approximate indicator of HPC specific compression work, while Nc describes core rotational speed.

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

**Rank 4 — High-pressure compressor (HPC) — compresseur haute pression — NON-ANNOTATED**

Chunk ID: 91371c0eb5060059b17908b39d233a102ceb42d5f81a0c3f48fc4d21a498d7b3

Ranks: {'vector': 3, 'bm25': 11, 'rrf': 3, 'cross_encoder': 4}

Scores: {'rrf': 0.12454212454212454, 'cross_encoder': 2.6007182598114014}

Title: High-pressure compressor (HPC) — compresseur haute pression

# High-pressure compressor (HPC) — compresseur haute pression

The HPC increases core-flow total pressure before combustion by receiving mechanical work from the high-pressure spool. The associated C-MAPSS outlet variables are T30 (total temperature), P30 (total pressure), Ps30 (static pressure). T24 describes LPC outlet total temperature; Nc and NRc describe core speed and corrected core speed, respectively.

Relevant physical principles: steady-flow energy balance, compressible flow, isentropic and polytropic compression, shaft power balance. See EQ-COMP, EQ-TOTAL, EQ-COMP, REL-P30-PS30, REL-HP. A rising T30 at unchanged T24 is not a unique signature of HPC degradation. Inlet total pressure, mass flow, operating point and efficiency must be considered.

**Rank 5 — T2 — Total temperature at fan inlet — NON-ANNOTATED**

Chunk ID: 08f1d341eb55432e0b1f4d9c3e63471cfe7bc437e9a9df9069d033ea844fd608

Ranks: {'vector': 6, 'bm25': 8, 'rrf': 6, 'cross_encoder': 5}

Scores: {'rrf': 0.11805555555555555, 'cross_encoder': 2.508880376815796}

Title: T2 — Total temperature at fan inlet

For a calorically perfect gas:

Tt = T + V²/(2 × cp)

T2 provides the upstream thermal reference for the core compression system.

The difference T24 - T2 characterizes the cumulative temperature increase along the low-pressure core compression path.

The difference T30 - T2 characterizes the cumulative temperature increase along the overall core compression path.

The ratios T24/T2 and T30/T2 describe the corresponding total temperature ratios.

Constant T2 does not imply constant compressor outlet temperatures because compressor work, pressure ratios and efficiencies may vary independently of the recorded inlet temperature.

T2 is also relevant to corrected rotational speed calculations, subject to the reference temperature and station conventions used by the simulator.

---

## Q032 — How does increasing T24 affect T30 if HPC pressure ratio and efficiency stay fixed?

Category: physical_relationships
Difficulty: intermediate
Candidates: 41

### RRF

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Compressor pressure, temperature and isentropic efficiency**

Chunk ID: 97648f191c61f4804c0abd030090f00b525289b1e20b086cc542cc20e14d3e9c

Ranks: {'vector': None, 'bm25': 22, 'rrf': 34, 'cross_encoder': 36}

Scores: {'rrf': 0.03125, 'cross_encoder': -3.4969100952148438}

Gap to top 5: 0.08804824561403508

Title: Compressor pressure, temperature and isentropic efficiency

# Compressor pressure, temperature and isentropic efficiency

Compression increases the total pressure and total enthalpy of the working fluid through mechanical work input.

For an isentropic compression of a calorically perfect gas:

Tt_out_s/Tt_in = (Pt_out/Pt_in)^((gamma - 1)/gamma)

The actual compressor isentropic efficiency is:

eta_c = (Tt_out_s - Tt_in)/(Tt_out - Tt_in)

Combining these equations gives:

Tt_out = Tt_in × [1 + (pi_c^((gamma - 1)/gamma) - 1)/eta_c]

where pi_c = Pt_out/Pt_in.

At constant inlet temperature and efficiency, increasing the compressor pressure ratio increases its outlet total temperature.

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

#### Retrieved top 5

**Rank 1 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: 002d9dfe5a9462018b604dd6f9f2041624ea2a33705ff968966a6cabd8067ccb

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 2}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 6.013660907745361}

Title: Compressor pressure, temperature and isentropic efficiency

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

**Rank 2 — Compressor pressure, temperature and isentropic efficiency — EXPECTED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 3, 'bm25': 2, 'rrf': 2, 'cross_encoder': 1}

Scores: {'rrf': 0.16025641025641024, 'cross_encoder': 6.691226005554199}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

**Rank 3 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: 1a9710a15bb1dd4334e7aca531305cebbed440d40c96ec0b1be06d61ea19267b

Ranks: {'vector': 2, 'bm25': 5, 'rrf': 3, 'cross_encoder': 4}

Scores: {'rrf': 0.15, 'cross_encoder': 4.525847434997559}

Title: P30 and Ps30 — HPC outlet total/static pressure

If P30 increases faster than Ps30 in relative terms, their ratio increases.

Changes in this pressure ratio may reflect changes in local flow conditions. They do not independently establish changes in mass flow rate, compressor efficiency or component health.
## Local Mach number and thermodynamic state

If P30 and Ps30 represent compatible total and static pressures at the same HPC outlet station, their ratio can be related to the local Mach number.

For a calorically perfect gas:

M = sqrt[2/(gamma - 1) × ((P30/Ps30)^((gamma - 1)/gamma) - 1)]

If T30 represents the corresponding local total temperature, the static temperature can be estimated as:

T_static = T30/[1 + (gamma - 1)/2 × M²]

The local flow velocity is:

V = M × sqrt(gamma × R × T_static)

**Rank 4 — Low-pressure and overall core compression — NON-ANNOTATED**

Chunk ID: 5d54eef2ca51364e4a31b87227f095de2e6cf537f45c909b6ac7e00f8ef312c5

Ranks: {'vector': 4, 'bm25': 3, 'rrf': 4, 'cross_encoder': 13}

Scores: {'rrf': 0.14835164835164835, 'cross_encoder': 2.6382040977478027}

Title: Low-pressure and overall core compression

delta_h_HPC = cp × (T30 - T24)

The low-pressure core compression contribution is:

delta_h_LP = cp × (T24 - T2)

For successive compatible total pressure stations, the overall pressure ratio is the product of the individual component pressure ratios.

If P2 is confirmed to represent the total pressure at the fan inlet, P30/P2 can be used as an overall core compression pressure ratio between these measurement stations.

It must not be interpreted as the isolated HPC pressure ratio.

A constant T2 does not require T30 to remain constant. T30 also depends on the temperature rise produced by the successive compression stages, their pressure ratios and their efficiencies.

**Rank 5 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: fd96c14c629ebb40d33fd52ef925873db93edfc6baa1f6edc92cb5d9c84272d1

Ranks: {'vector': 5, 'bm25': 9, 'rrf': 5, 'cross_encoder': 14}

Scores: {'rrf': 0.11929824561403508, 'cross_encoder': 2.1063430309295654}

Title: P30 and Ps30 — HPC outlet total/static pressure

**Related sensors:** P30, Ps30, T30.

P30 and Ps30 describe different pressure quantities at the HPC outlet.

P30 includes the effect of fluid motion through the stagnation pressure definition, whereas Ps30 represents local static pressure.

Under compatible flow conditions, the ratio P30/Ps30 is related to the local Mach number.

If both pressures increase proportionally, their ratio remains constant, which is consistent with approximately constant local Mach number under constant gas properties.

If P30 increases faster than Ps30 in relative terms, their ratio increases.

### CROSS_ENCODER

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Compressor pressure, temperature and isentropic efficiency**

Chunk ID: 97648f191c61f4804c0abd030090f00b525289b1e20b086cc542cc20e14d3e9c

Ranks: {'vector': None, 'bm25': 22, 'rrf': 34, 'cross_encoder': 36}

Scores: {'rrf': 0.03125, 'cross_encoder': -3.4969100952148438}

Gap to top 5: 7.512083053588867

Title: Compressor pressure, temperature and isentropic efficiency

# Compressor pressure, temperature and isentropic efficiency

Compression increases the total pressure and total enthalpy of the working fluid through mechanical work input.

For an isentropic compression of a calorically perfect gas:

Tt_out_s/Tt_in = (Pt_out/Pt_in)^((gamma - 1)/gamma)

The actual compressor isentropic efficiency is:

eta_c = (Tt_out_s - Tt_in)/(Tt_out - Tt_in)

Combining these equations gives:

Tt_out = Tt_in × [1 + (pi_c^((gamma - 1)/gamma) - 1)/eta_c]

where pi_c = Pt_out/Pt_in.

At constant inlet temperature and efficiency, increasing the compressor pressure ratio increases its outlet total temperature.

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

#### Retrieved top 5

**Rank 1 — Compressor pressure, temperature and isentropic efficiency — EXPECTED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 3, 'bm25': 2, 'rrf': 2, 'cross_encoder': 1}

Scores: {'rrf': 0.16025641025641024, 'cross_encoder': 6.691226005554199}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

**Rank 2 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: 002d9dfe5a9462018b604dd6f9f2041624ea2a33705ff968966a6cabd8067ccb

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 2}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 6.013660907745361}

Title: Compressor pressure, temperature and isentropic efficiency

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

**Rank 3 — Combustion, fuel-air ratio and energy balance — NON-ANNOTATED**

Chunk ID: d52effab2d863c452ddcf9bfd92f72c59f98f39c2e6e4e56b915a7b81ad43c5e

Ranks: {'vector': 9, 'bm25': 6, 'rrf': 6, 'cross_encoder': 3}

Scores: {'rrf': 0.11513157894736842, 'cross_encoder': 5.091794967651367}

Title: Combustion, fuel-air ratio and energy balance

Using a constant-specific-heat approximation:

cp_air × Tt_in + eta_b × f × LHV
= (1 + f) × cp_gas × Tt_out

At fixed inlet temperature, gas properties and combustion efficiency, increasing fuel-to-air ratio generally increases combustor outlet total temperature within the normal operating range.

T30 represents the HPC outlet total temperature and can approximate the combustor inlet total temperature when intervening effects are negligible.

P30 represents the HPC outlet total pressure. Real combustion produces a total pressure loss, whereas the ideal Brayton cycle assumes constant-pressure heat addition.

**Rank 4 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: 1a9710a15bb1dd4334e7aca531305cebbed440d40c96ec0b1be06d61ea19267b

Ranks: {'vector': 2, 'bm25': 5, 'rrf': 3, 'cross_encoder': 4}

Scores: {'rrf': 0.15, 'cross_encoder': 4.525847434997559}

Title: P30 and Ps30 — HPC outlet total/static pressure

If P30 increases faster than Ps30 in relative terms, their ratio increases.

Changes in this pressure ratio may reflect changes in local flow conditions. They do not independently establish changes in mass flow rate, compressor efficiency or component health.
## Local Mach number and thermodynamic state

If P30 and Ps30 represent compatible total and static pressures at the same HPC outlet station, their ratio can be related to the local Mach number.

For a calorically perfect gas:

M = sqrt[2/(gamma - 1) × ((P30/Ps30)^((gamma - 1)/gamma) - 1)]

If T30 represents the corresponding local total temperature, the static temperature can be estimated as:

T_static = T30/[1 + (gamma - 1)/2 × M²]

The local flow velocity is:

V = M × sqrt(gamma × R × T_static)

**Rank 5 — Turbine expansion, work and efficiency — NON-ANNOTATED**

Chunk ID: 1c1ab878e20bf0ca3db30c62b36b690e918a6349be7b2260ad61d2b63635f974

Ranks: {'vector': None, 'bm25': 7, 'rrf': 19, 'cross_encoder': 5}

Scores: {'rrf': 0.058823529411764705, 'cross_encoder': 4.015172958374023}

Title: Turbine expansion, work and efficiency

The actual outlet total temperature is therefore:

Tt_out = Tt_in × [1 - eta_t × (1 - (Pt_out/Pt_in)^((gamma - 1)/gamma))]

At fixed turbine inlet temperature and pressure ratio, decreasing turbine efficiency reduces the extracted specific work and increases the outlet total temperature.

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

T50 measures the LPT outlet total temperature.

T50 alone cannot determine turbine work or turbine efficiency because the corresponding turbine inlet temperature and pressure ratio are required.

Cooling flows such as W31 and W32 introduce additional mass and enthalpy terms, limiting the direct applicability of the uncooled turbine model.

## Polytropic efficiency

---

## Q033 — Why can P30 change even when P2 is constant?

Category: physical_relationships
Difficulty: intermediate
Candidates: 45

### RRF

Recall@5: 0.00%
Candidate recall: 50.00%

#### Expected chunks missed

**Low-pressure and overall core compression**

Chunk ID: 5d54eef2ca51364e4a31b87227f095de2e6cf537f45c909b6ac7e00f8ef312c5

Ranks: {'vector': 17, 'bm25': 2, 'rrf': 6, 'cross_encoder': 1}

Scores: {'rrf': 0.12037037037037036, 'cross_encoder': 3.5376882553100586}

Gap to top 5: 0.0

Title: Low-pressure and overall core compression

delta_h_HPC = cp × (T30 - T24)

The low-pressure core compression contribution is:

delta_h_LP = cp × (T24 - T2)

For successive compatible total pressure stations, the overall pressure ratio is the product of the individual component pressure ratios.

If P2 is confirmed to represent the total pressure at the fan inlet, P30/P2 can be used as an overall core compression pressure ratio between these measurement stations.

It must not be interpreted as the isolated HPC pressure ratio.

A constant T2 does not require T30 to remain constant. T30 also depends on the temperature rise produced by the successive compression stages, their pressure ratios and their efficiencies.

#### Retrieved top 5

**Rank 1 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: fd96c14c629ebb40d33fd52ef925873db93edfc6baa1f6edc92cb5d9c84272d1

Ranks: {'vector': 1, 'bm25': 9, 'rrf': 1, 'cross_encoder': 3}

Scores: {'rrf': 0.14354066985645933, 'cross_encoder': 2.328218936920166}

Title: P30 and Ps30 — HPC outlet total/static pressure

**Related sensors:** P30, Ps30, T30.

P30 and Ps30 describe different pressure quantities at the HPC outlet.

P30 includes the effect of fluid motion through the stagnation pressure definition, whereas Ps30 represents local static pressure.

Under compatible flow conditions, the ratio P30/Ps30 is related to the local Mach number.

If both pressures increase proportionally, their ratio remains constant, which is consistent with approximately constant local Mach number under constant gas properties.

If P30 increases faster than Ps30 in relative terms, their ratio increases.

**Rank 2 — epr — Engine pressure ratio — NON-ANNOTATED**

Chunk ID: 684a4ad1d9aff270dee7db991a037288a41b97062cd88470d5b174bffaa3d61b

Ranks: {'vector': 10, 'bm25': 1, 'rrf': 2, 'cross_encoder': 7}

Scores: {'rrf': 0.14090909090909093, 'cross_encoder': 0.12788143754005432}

Title: epr — Engine pressure ratio

The engine pressure ratio is defined as:

epr = P50 / P2

The corresponding numerator pressure can therefore be reconstructed as:

P50 = epr * P2

An increasing epr may result from increasing P50, decreasing P2, or a combination of both.

At constant P2, increasing epr corresponds to increasing P50.

At constant P50, decreasing P2 increases epr.

P50 is not independently listed among the standard C-MAPSS sensor variables.

Engine pressure ratio is a global engine pressure relationship and must not be confused with the HPC compression ratio.

Reconstruction requires original, compatible pressure units and unnormalized variables.

**Rank 3 — Phi — Ratio of fuel flow to Ps30 — NON-ANNOTATED**

Chunk ID: 0396dd9ed6abb12f7515816da5512a9f9c5f311b18cd7678464cad2539aad111

Ranks: {'vector': 8, 'bm25': 4, 'rrf': 3, 'cross_encoder': 4}

Scores: {'rrf': 0.12698412698412698, 'cross_encoder': 2.1745734214782715}

Title: Phi — Ratio of fuel flow to Ps30

Phi is defined as fuel flow divided by HPC outlet static pressure:

Phi = fuel_flow / Ps30

Consequently:

fuel_flow = Phi * Ps30

An increasing Phi does not necessarily indicate increasing fuel flow because Ps30 may also change.

At constant Ps30, an increase in Phi corresponds to increasing fuel flow.

At constant fuel flow, decreasing Ps30 increases Phi.

The product Phi * Ps30 can be used to reconstruct the corresponding fuel flow when the original variables have compatible units and have not been independently normalized.

Fuel flow and combustor fuel-to-air ratio farB are different quantities. Their relationship also depends on combustor airflow.

**Rank 4 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: b0bb4877552204a8df0b3e6a852b4ae6631b7c146f4cd8bb884e812737053097

Ranks: {'vector': 5, 'bm25': 7, 'rrf': 4, 'cross_encoder': 13}

Scores: {'rrf': 0.12549019607843137, 'cross_encoder': -2.4195830821990967}

Title: P30 and Ps30 — HPC outlet total/static pressure

# P30 and Ps30 — HPC outlet total/static pressure

Physical principle and sensor mapping — P30 is HPC outlet total pressure and Ps30 is HPC outlet static pressure in the supplied table (S12, p.1). NASA S10 §2.2 defines total pressure through reversible adiabatic deceleration and relates it to static pressure and Mach number for a perfect gas. Application to these two variables requires a common flow state and compatible absolute pressure units. Neither the source nor the sensor table establishes a specific fault signature or mass-flow change. See EQ-TOTAL for the source equation.


## Joint interpretation of HPC outlet pressures

**Related sensors:** P30, Ps30, T30.

P30 and Ps30 describe different pressure quantities at the HPC outlet.

**Rank 5 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: 1a9710a15bb1dd4334e7aca531305cebbed440d40c96ec0b1be06d61ea19267b

Ranks: {'vector': 2, 'bm25': 17, 'rrf': 5, 'cross_encoder': 6}

Scores: {'rrf': 0.12037037037037036, 'cross_encoder': 0.9920737743377686}

Title: P30 and Ps30 — HPC outlet total/static pressure

If P30 increases faster than Ps30 in relative terms, their ratio increases.

Changes in this pressure ratio may reflect changes in local flow conditions. They do not independently establish changes in mass flow rate, compressor efficiency or component health.
## Local Mach number and thermodynamic state

If P30 and Ps30 represent compatible total and static pressures at the same HPC outlet station, their ratio can be related to the local Mach number.

For a calorically perfect gas:

M = sqrt[2/(gamma - 1) × ((P30/Ps30)^((gamma - 1)/gamma) - 1)]

If T30 represents the corresponding local total temperature, the static temperature can be estimated as:

T_static = T30/[1 + (gamma - 1)/2 × M²]

The local flow velocity is:

V = M × sqrt(gamma × R × T_static)

---

## Q041 — How can changes in Nc influence T30 and P30?

Category: physical_relationships
Difficulty: complex
Candidates: 42

### RRF

Recall@5: 0.00%
Candidate recall: 66.67%

#### Expected chunks missed

**Compressor operating maps and operating conditions**

Chunk ID: 3c0e7da57789a186cae5b4e1add24be48551799b571803db46e24c9b09f2b5a2

Ranks: {'vector': 27, 'bm25': 9, 'rrf': 13, 'cross_encoder': 13}

Scores: {'rrf': 0.07965860597439545, 'cross_encoder': 0.3369816541671753}

Gap to top 5: 0.03297875666296719

Title: Compressor operating maps and operating conditions

At a given rotational speed, different mass flow rates can correspond to different pressure ratios and efficiencies.

Therefore, rotational speed alone does not uniquely determine compressor outlet pressure or temperature.

Variable stator vanes and compressor bleed valves modify airflow conditions and compressor operating characteristics, particularly during off-design operation.

Nc and NRc provide information about core shaft speed. Nf and NRf provide information about fan or low-pressure shaft speed.

P30 and T30 describe HPC outlet thermodynamic conditions, but they are insufficient to locate an exact HPC operating point without additional information such as inlet pressure, corrected airflow and the appropriate compressor map.

**Compression work, shaft power and torque**

Chunk ID: 7860866b2ba4673398026ae62b51c4ccde31c9376a44286142d54536fc9b6e10

Ranks: {'vector': None, 'bm25': 15, 'rrf': 26, 'cross_encoder': 11}

Scores: {'rrf': 0.04, 'cross_encoder': 0.6677695512771606}

Gap to top 5: 0.07263736263736265

Title: Compression work, shaft power and torque

specific_work is proportional to N²

For constant specific heat:

Tt_out - Tt_in = specific_work/cp

An increase in rotational speed can therefore increase compressor temperature rise and pressure ratio when comparable aerodynamic conditions and efficiencies are maintained.

However, the work coefficient depends on airflow, blade geometry, incidence and operating point. The quadratic speed relationship is not a universal law for arbitrary operating conditions.

For C-MAPSS, T30 - T24 provides an approximate indicator of HPC specific compression work, while Nc describes core rotational speed.

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

#### Retrieved top 5

**Rank 1 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: e149335a31088064309db71901677858aa46223b51f0d962779bd27a54e00056

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 4.373000144958496}

Title: HPC–HPT interaction — high-pressure spool power balance

The rotational acceleration of the high-pressure spool depends on the difference between turbine driving torque and compressor resisting torque:

J * d(omega)/dt = torque_HPT - torque_HPC - torque_losses

An increase in Nc indicates a positive net accelerating torque over the corresponding physical time interval.

Changes in core speed influence the compressor operating point and can modify pressure ratio, airflow and temperature rise.

However, compressor pressure and temperature are not determined by rotational speed alone. They also depend on corrected airflow, inlet conditions, component health and engine control.

A correlation between Nc and P30 does not establish a unique causal direction.

## High-pressure shaft energy balance

**Rank 2 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: 1a9710a15bb1dd4334e7aca531305cebbed440d40c96ec0b1be06d61ea19267b

Ranks: {'vector': 5, 'bm25': 3, 'rrf': 2, 'cross_encoder': 4}

Scores: {'rrf': 0.14358974358974358, 'cross_encoder': 3.5737624168395996}

Title: P30 and Ps30 — HPC outlet total/static pressure

If P30 increases faster than Ps30 in relative terms, their ratio increases.

Changes in this pressure ratio may reflect changes in local flow conditions. They do not independently establish changes in mass flow rate, compressor efficiency or component health.
## Local Mach number and thermodynamic state

If P30 and Ps30 represent compatible total and static pressures at the same HPC outlet station, their ratio can be related to the local Mach number.

For a calorically perfect gas:

M = sqrt[2/(gamma - 1) × ((P30/Ps30)^((gamma - 1)/gamma) - 1)]

If T30 represents the corresponding local total temperature, the static temperature can be estimated as:

T_static = T30/[1 + (gamma - 1)/2 × M²]

The local flow velocity is:

V = M × sqrt(gamma × R × T_static)

**Rank 3 — Sensor dependencies — residuals, correlation and operating context — NON-ANNOTATED**

Chunk ID: afed6ac25556756ae73ade983fe0ada8492781b60a86a8c8e4f1aaeb8c80a9b9

Ranks: {'vector': 2, 'bm25': 8, 'rrf': 3, 'cross_encoder': 3}

Scores: {'rrf': 0.1388888888888889, 'cross_encoder': 3.576539993286133}

Title: Sensor dependencies — residuals, correlation and operating context

Correlation or lag between T24 and T30, or Nc and P30, can arise from common operating conditions or control. Correlation does not establish causal direction. Compare within regimes and account for shared trends and autocorrelation.

## Physical relationships and multivariate residuals

Physical relationships between engine variables can support multivariate monitoring.

A reference model may estimate an expected sensor value from related variables and operating conditions.

The difference between the observed value and the expected value defines a residual:

residual = observed_value - expected_value

For example, an expected T30 may be estimated from T24, pressure-related variables, rotational speed and operating conditions.

**Rank 4 — Low-pressure spool power balance and T24–T50 coupling — NON-ANNOTATED**

Chunk ID: 88f6a33ccef8829212e901fb9058064622dc76c8ea1e0cc507b813970c88fd3a

Ranks: {'vector': 12, 'bm25': 4, 'rrf': 4, 'cross_encoder': 5}

Scores: {'rrf': 0.11688311688311688, 'cross_encoder': 3.2753326892852783}

Title: Low-pressure spool power balance and T24–T50 coupling

However, changes in fuel flow, turbine inlet conditions, mass flow and engine control may modify this relationship.

There is no universal positive or negative relationship between T24 and T50 across operating cycles.

## Shaft dynamics

A net torque imbalance changes fan speed; speed alone cannot identify driving or resisting torque. Changes in Nf can influence P15 and airflow distribution depending on maps and control. The NASA ITB architecture is an example of equilibrium power matching, not a C-MAPSS station model. See REL-DYN-TORQUE.

**Rank 5 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: 002d9dfe5a9462018b604dd6f9f2041624ea2a33705ff968966a6cabd8067ccb

Ranks: {'vector': 3, 'bm25': 18, 'rrf': 5, 'cross_encoder': 7}

Scores: {'rrf': 0.11263736263736264, 'cross_encoder': 2.565722942352295}

Title: Compressor pressure, temperature and isentropic efficiency

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

### CROSS_ENCODER

Recall@5: 0.00%
Candidate recall: 66.67%

#### Expected chunks missed

**Compressor operating maps and operating conditions**

Chunk ID: 3c0e7da57789a186cae5b4e1add24be48551799b571803db46e24c9b09f2b5a2

Ranks: {'vector': 27, 'bm25': 9, 'rrf': 13, 'cross_encoder': 13}

Scores: {'rrf': 0.07965860597439545, 'cross_encoder': 0.3369816541671753}

Gap to top 5: 2.938351035118103

Title: Compressor operating maps and operating conditions

At a given rotational speed, different mass flow rates can correspond to different pressure ratios and efficiencies.

Therefore, rotational speed alone does not uniquely determine compressor outlet pressure or temperature.

Variable stator vanes and compressor bleed valves modify airflow conditions and compressor operating characteristics, particularly during off-design operation.

Nc and NRc provide information about core shaft speed. Nf and NRf provide information about fan or low-pressure shaft speed.

P30 and T30 describe HPC outlet thermodynamic conditions, but they are insufficient to locate an exact HPC operating point without additional information such as inlet pressure, corrected airflow and the appropriate compressor map.

**Compression work, shaft power and torque**

Chunk ID: 7860866b2ba4673398026ae62b51c4ccde31c9376a44286142d54536fc9b6e10

Ranks: {'vector': None, 'bm25': 15, 'rrf': 26, 'cross_encoder': 11}

Scores: {'rrf': 0.04, 'cross_encoder': 0.6677695512771606}

Gap to top 5: 2.6075631380081177

Title: Compression work, shaft power and torque

specific_work is proportional to N²

For constant specific heat:

Tt_out - Tt_in = specific_work/cp

An increase in rotational speed can therefore increase compressor temperature rise and pressure ratio when comparable aerodynamic conditions and efficiencies are maintained.

However, the work coefficient depends on airflow, blade geometry, incidence and operating point. The quadratic speed relationship is not a universal law for arbitrary operating conditions.

For C-MAPSS, T30 - T24 provides an approximate indicator of HPC specific compression work, while Nc describes core rotational speed.

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

#### Retrieved top 5

**Rank 1 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: e149335a31088064309db71901677858aa46223b51f0d962779bd27a54e00056

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 4.373000144958496}

Title: HPC–HPT interaction — high-pressure spool power balance

The rotational acceleration of the high-pressure spool depends on the difference between turbine driving torque and compressor resisting torque:

J * d(omega)/dt = torque_HPT - torque_HPC - torque_losses

An increase in Nc indicates a positive net accelerating torque over the corresponding physical time interval.

Changes in core speed influence the compressor operating point and can modify pressure ratio, airflow and temperature rise.

However, compressor pressure and temperature are not determined by rotational speed alone. They also depend on corrected airflow, inlet conditions, component health and engine control.

A correlation between Nc and P30 does not establish a unique causal direction.

## High-pressure shaft energy balance

**Rank 2 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: 8c4e66f1ac767784d96ed5e8f2b3a58558e95497041f704f549256ddc291d2b0

Ranks: {'vector': 21, 'bm25': 6, 'rrf': 9, 'cross_encoder': 2}

Scores: {'rrf': 0.09475806451612903, 'cross_encoder': 3.6643073558807373}

Title: HPC–HPT interaction — high-pressure spool power balance

A correlation between Nc and P30 does not establish a unique causal direction.

## High-pressure shaft energy balance

In a conventional two-spool turbofan, the high-pressure turbine supplies mechanical power to the high-pressure compressor.

Under steady-state operating conditions:

eta_m_HP × Power_HPT = Power_HPC + Power_accessories_HP

For simplified adiabatic component models:

Power_HPC = mass_flow_air × cp_air × (T30 - T24)

Power_HPT = mass_flow_gas × (ht_HPT_in - ht_HPT_out)

An increase in HPC power demand must be matched by the available HPT power during steady operation.

During transient operation, a mismatch between turbine torque and compressor resisting torque changes the rotational speed of the high-pressure shaft.

**Rank 3 — Sensor dependencies — residuals, correlation and operating context — NON-ANNOTATED**

Chunk ID: afed6ac25556756ae73ade983fe0ada8492781b60a86a8c8e4f1aaeb8c80a9b9

Ranks: {'vector': 2, 'bm25': 8, 'rrf': 3, 'cross_encoder': 3}

Scores: {'rrf': 0.1388888888888889, 'cross_encoder': 3.576539993286133}

Title: Sensor dependencies — residuals, correlation and operating context

Correlation or lag between T24 and T30, or Nc and P30, can arise from common operating conditions or control. Correlation does not establish causal direction. Compare within regimes and account for shared trends and autocorrelation.

## Physical relationships and multivariate residuals

Physical relationships between engine variables can support multivariate monitoring.

A reference model may estimate an expected sensor value from related variables and operating conditions.

The difference between the observed value and the expected value defines a residual:

residual = observed_value - expected_value

For example, an expected T30 may be estimated from T24, pressure-related variables, rotational speed and operating conditions.

**Rank 4 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: 1a9710a15bb1dd4334e7aca531305cebbed440d40c96ec0b1be06d61ea19267b

Ranks: {'vector': 5, 'bm25': 3, 'rrf': 2, 'cross_encoder': 4}

Scores: {'rrf': 0.14358974358974358, 'cross_encoder': 3.5737624168395996}

Title: P30 and Ps30 — HPC outlet total/static pressure

If P30 increases faster than Ps30 in relative terms, their ratio increases.

Changes in this pressure ratio may reflect changes in local flow conditions. They do not independently establish changes in mass flow rate, compressor efficiency or component health.
## Local Mach number and thermodynamic state

If P30 and Ps30 represent compatible total and static pressures at the same HPC outlet station, their ratio can be related to the local Mach number.

For a calorically perfect gas:

M = sqrt[2/(gamma - 1) × ((P30/Ps30)^((gamma - 1)/gamma) - 1)]

If T30 represents the corresponding local total temperature, the static temperature can be estimated as:

T_static = T30/[1 + (gamma - 1)/2 × M²]

The local flow velocity is:

V = M × sqrt(gamma × R × T_static)

**Rank 5 — Low-pressure spool power balance and T24–T50 coupling — NON-ANNOTATED**

Chunk ID: 88f6a33ccef8829212e901fb9058064622dc76c8ea1e0cc507b813970c88fd3a

Ranks: {'vector': 12, 'bm25': 4, 'rrf': 4, 'cross_encoder': 5}

Scores: {'rrf': 0.11688311688311688, 'cross_encoder': 3.2753326892852783}

Title: Low-pressure spool power balance and T24–T50 coupling

However, changes in fuel flow, turbine inlet conditions, mass flow and engine control may modify this relationship.

There is no universal positive or negative relationship between T24 and T50 across operating cycles.

## Shaft dynamics

A net torque imbalance changes fan speed; speed alone cannot identify driving or resisting torque. Changes in Nf can influence P15 and airflow distribution depending on maps and control. The NASA ITB architecture is an example of equilibrium power matching, not a C-MAPSS station model. See REL-DYN-TORQUE.

---

## Q042 — How can changes in Nf influence T24?

Category: physical_relationships
Difficulty: complex
Candidates: 46

### RRF

Recall@5: 33.33%
Candidate recall: 66.67%

#### Expected chunks missed

**Compression work, shaft power and torque**

Chunk ID: 7860866b2ba4673398026ae62b51c4ccde31c9376a44286142d54536fc9b6e10

Ranks: {'vector': None, 'bm25': 7, 'rrf': 19, 'cross_encoder': 3}

Scores: {'rrf': 0.058823529411764705, 'cross_encoder': 1.813341498374939}

Gap to top 5: 0.04309954751131222

Title: Compression work, shaft power and torque

specific_work is proportional to N²

For constant specific heat:

Tt_out - Tt_in = specific_work/cp

An increase in rotational speed can therefore increase compressor temperature rise and pressure ratio when comparable aerodynamic conditions and efficiencies are maintained.

However, the work coefficient depends on airflow, blade geometry, incidence and operating point. The quadratic speed relationship is not a universal law for arbitrary operating conditions.

For C-MAPSS, T30 - T24 provides an approximate indicator of HPC specific compression work, while Nc describes core rotational speed.

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

#### Retrieved top 5

**Rank 1 — Low-pressure spool power balance and T24–T50 coupling — EXPECTED**

Chunk ID: 88f6a33ccef8829212e901fb9058064622dc76c8ea1e0cc507b813970c88fd3a

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 6.6885986328125}

Title: Low-pressure spool power balance and T24–T50 coupling

However, changes in fuel flow, turbine inlet conditions, mass flow and engine control may modify this relationship.

There is no universal positive or negative relationship between T24 and T50 across operating cycles.

## Shaft dynamics

A net torque imbalance changes fan speed; speed alone cannot identify driving or resisting torque. Changes in Nf can influence P15 and airflow distribution depending on maps and control. The NASA ITB architecture is an example of equilibrium power matching, not a C-MAPSS station model. See REL-DYN-TORQUE.

**Rank 2 — Compression work, shaft power and torque — NON-ANNOTATED**

Chunk ID: 8c0966d552d461b9ab152fcccd1f4546a0125c26641dc1065966eeaaafe9e3e6

Ranks: {'vector': 2, 'bm25': 11, 'rrf': 2, 'cross_encoder': 2}

Scores: {'rrf': 0.13095238095238093, 'cross_encoder': 2.0013673305511475}

Title: Compression work, shaft power and torque

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

Neither rotational speed nor temperature rise alone determines shaft torque or total shaft power.

**Rank 3 — Sensor trend — linear temporal regression and drift — NON-ANNOTATED**

Chunk ID: 8b7623e55d9013d1501ac1e887c344a9e75d4f7bf37cdb313346f3eb0a0d7794

Ranks: {'vector': 9, 'bm25': 8, 'rrf': 3, 'cross_encoder': 9}

Scores: {'rrf': 0.10818713450292397, 'cross_encoder': -1.678494930267334}

Title: Sensor trend — linear temporal regression and drift

A temporal trend describes the evolution of a variable at a given station over successive observations.

For example, T30 being higher than T24 is consistent with normal compression. However, an increasing T30 over successive engine cycles requires a separate explanation.

Changes in operating conditions, component efficiency, airflow, engine control and measurement errors can produce temporal trends.

Steady-state thermodynamic equations provide conditional interpretation mechanisms but do not independently predict the direction of long-term sensor trends.

Sensor trends should be compared under similar operating conditions whenever possible.

**Rank 4 — BPR — Bypass ratio — NON-ANNOTATED**

Chunk ID: 84819844ef1bd795ea42f364f2d7a2acfb44af897e1683126d0c36f06a6de827

Ranks: {'vector': 19, 'bm25': 4, 'rrf': 4, 'cross_encoder': 31}

Scores: {'rrf': 0.10591133004926108, 'cross_encoder': -8.032615661621094}

Title: BPR — Bypass ratio

An increasing bypass ratio may result from increasing bypass airflow, decreasing core airflow, or simultaneous changes in both.

Fan operating conditions influence the distribution of airflow between the bypass duct and engine core.

P15 represents total pressure in the bypass duct, but it does not directly measure bypass mass flow rate.

An increase in P15 does not necessarily imply an increase in BPR.

Bypass ratio variations within one engine must be distinguished from design comparisons between engines with different nominal bypass ratios.

**Rank 5 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: a36218933a0d53b7ee2d36976c2c2be18d4874cf0c9f17a363629a3bf058f2e5

Ranks: {'vector': 30, 'bm25': 3, 'rrf': 5, 'cross_encoder': 4}

Scores: {'rrf': 0.10192307692307692, 'cross_encoder': -0.18687419593334198}

Title: Turbine performance maps and HPT–LPT coupling

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

A variation in T50 cannot be uniquely attributed to one turbine because intermediate turbine temperatures and pressures are not directly available in the standard dataset.

For a simplified uncooled flow without interstage combustion, ht50 = ht_HPT_in - w_HPT - w_LPT. See EQ-TURB for expansion equations.

---

## Q043 — How can W31 and W32 influence T50?

Category: physical_relationships
Difficulty: complex
Candidates: 41

### RRF

Recall@5: 66.67%
Candidate recall: 100.00%

#### Expected chunks missed

**Turbine cooling, bleed extraction and mixing**

Chunk ID: 81e5e16e2a8c7617b6e91f0de90f8515f583197fbf5b16be7a5d24aaa0750d8f

Ranks: {'vector': None, 'bm25': 10, 'rrf': 24, 'cross_encoder': 8}

Scores: {'rrf': 0.05, 'cross_encoder': 0.8809316158294678}

Gap to top 5: 0.07698412698412697

Title: Turbine cooling, bleed extraction and mixing

For simplified adiabatic mixing of hot gas and cooling air without shaft work:

mass_flow_mix = mass_flow_hot + mass_flow_cool

ht_mix = (mass_flow_hot × ht_hot + mass_flow_cool × ht_cool)/(mass_flow_hot + mass_flow_cool)

At fixed hot gas conditions and cooling air enthalpy, increasing the cooling mass flow decreases the mixed total enthalpy if the cooling air enthalpy is lower than the hot gas enthalpy.

However, turbine cooling also affects aerodynamic losses, turbine work extraction, component matching and metal temperatures.

W31 and W32 represent cooling bleed mass flows associated with the high-pressure and low-pressure turbines.

htBleed represents a bleed enthalpy quantity whose exact measurement convention must be verified.

#### Retrieved top 5

**Rank 1 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: a36218933a0d53b7ee2d36976c2c2be18d4874cf0c9f17a363629a3bf058f2e5

Ranks: {'vector': 1, 'bm25': 3, 'rrf': 1, 'cross_encoder': 3}

Scores: {'rrf': 0.16783216783216784, 'cross_encoder': 3.5382611751556396}

Title: Turbine performance maps and HPT–LPT coupling

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

A variation in T50 cannot be uniquely attributed to one turbine because intermediate turbine temperatures and pressures are not directly available in the standard dataset.

For a simplified uncooled flow without interstage combustion, ht50 = ht_HPT_in - w_HPT - w_LPT. See EQ-TURB for expansion equations.

**Rank 2 — Turbine performance maps and HPT–LPT coupling — EXPECTED**

Chunk ID: 8b482a587691485c2aab1e9967ff7c7b8fd5e8a011dbe89dee6f17d02205a043

Ranks: {'vector': 4, 'bm25': 1, 'rrf': 2, 'cross_encoder': 2}

Scores: {'rrf': 0.16233766233766234, 'cross_encoder': 5.5220417976379395}

Title: Turbine performance maps and HPT–LPT coupling

A turbine map must not be reconstructed from T50 and rotational speed alone.

## HPT–LPT coupling

**Related sensors:** T50, Nc, Nf, W31, W32, farB.

The high-pressure turbine extracts energy from the combustion gases to drive the high-pressure compressor.

The gas leaving the HPT subsequently enters the LPT in a conventional two-spool turbofan without interstage combustion.

The thermodynamic outlet conditions of the HPT therefore influence the inlet conditions of the LPT.

The LPT extracts additional energy to drive the fan and low-pressure compressor.

T50 represents the total temperature after these successive expansion processes.

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

**Rank 3 — Turbine cooling, bleed extraction and mixing — EXPECTED**

Chunk ID: 9af2cb9117cd2d17abd964fec470d07ce8425fdab1ff1c389c30893d6f5d546b

Ranks: {'vector': 5, 'bm25': 2, 'rrf': 3, 'cross_encoder': 1}

Scores: {'rrf': 0.15, 'cross_encoder': 5.561288356781006}

Title: Turbine cooling, bleed extraction and mixing

htBleed represents a bleed enthalpy quantity whose exact measurement convention must be verified.

An increase in W31 or W32 does not necessarily produce a decrease in T50 because combustion conditions, turbine work and gas mass flow may also change.

Cooling effectiveness depends on coolant temperature, pressure, flow, geometry and hot gas conditions. Gas mixing temperature is distinct from blade metal temperature.

**Rank 4 — Low-pressure spool power balance and T24–T50 coupling — NON-ANNOTATED**

Chunk ID: 88f6a33ccef8829212e901fb9058064622dc76c8ea1e0cc507b813970c88fd3a

Ranks: {'vector': 3, 'bm25': 5, 'rrf': 4, 'cross_encoder': 5}

Scores: {'rrf': 0.14358974358974358, 'cross_encoder': 2.787046194076538}

Title: Low-pressure spool power balance and T24–T50 coupling

However, changes in fuel flow, turbine inlet conditions, mass flow and engine control may modify this relationship.

There is no universal positive or negative relationship between T24 and T50 across operating cycles.

## Shaft dynamics

A net torque imbalance changes fan speed; speed alone cannot identify driving or resisting torque. Changes in Nf can influence P15 and airflow distribution depending on maps and control. The NASA ITB architecture is an example of equilibrium power matching, not a C-MAPSS station model. See REL-DYN-TORQUE.

**Rank 5 — Turbine expansion, work and efficiency — NON-ANNOTATED**

Chunk ID: 1c1ab878e20bf0ca3db30c62b36b690e918a6349be7b2260ad61d2b63635f974

Ranks: {'vector': 8, 'bm25': 4, 'rrf': 5, 'cross_encoder': 4}

Scores: {'rrf': 0.12698412698412698, 'cross_encoder': 3.5088748931884766}

Title: Turbine expansion, work and efficiency

The actual outlet total temperature is therefore:

Tt_out = Tt_in × [1 - eta_t × (1 - (Pt_out/Pt_in)^((gamma - 1)/gamma))]

At fixed turbine inlet temperature and pressure ratio, decreasing turbine efficiency reduces the extracted specific work and increases the outlet total temperature.

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

T50 measures the LPT outlet total temperature.

T50 alone cannot determine turbine work or turbine efficiency because the corresponding turbine inlet temperature and pressure ratio are required.

Cooling flows such as W31 and W32 introduce additional mass and enthalpy terms, limiting the direct applicability of the uncooled turbine model.

## Polytropic efficiency

### CROSS_ENCODER

Recall@5: 66.67%
Candidate recall: 100.00%

#### Expected chunks missed

**Turbine cooling, bleed extraction and mixing**

Chunk ID: 81e5e16e2a8c7617b6e91f0de90f8515f583197fbf5b16be7a5d24aaa0750d8f

Ranks: {'vector': None, 'bm25': 10, 'rrf': 24, 'cross_encoder': 8}

Scores: {'rrf': 0.05, 'cross_encoder': 0.8809316158294678}

Gap to top 5: 1.9061145782470703

Title: Turbine cooling, bleed extraction and mixing

For simplified adiabatic mixing of hot gas and cooling air without shaft work:

mass_flow_mix = mass_flow_hot + mass_flow_cool

ht_mix = (mass_flow_hot × ht_hot + mass_flow_cool × ht_cool)/(mass_flow_hot + mass_flow_cool)

At fixed hot gas conditions and cooling air enthalpy, increasing the cooling mass flow decreases the mixed total enthalpy if the cooling air enthalpy is lower than the hot gas enthalpy.

However, turbine cooling also affects aerodynamic losses, turbine work extraction, component matching and metal temperatures.

W31 and W32 represent cooling bleed mass flows associated with the high-pressure and low-pressure turbines.

htBleed represents a bleed enthalpy quantity whose exact measurement convention must be verified.

#### Retrieved top 5

**Rank 1 — Turbine cooling, bleed extraction and mixing — EXPECTED**

Chunk ID: 9af2cb9117cd2d17abd964fec470d07ce8425fdab1ff1c389c30893d6f5d546b

Ranks: {'vector': 5, 'bm25': 2, 'rrf': 3, 'cross_encoder': 1}

Scores: {'rrf': 0.15, 'cross_encoder': 5.561288356781006}

Title: Turbine cooling, bleed extraction and mixing

htBleed represents a bleed enthalpy quantity whose exact measurement convention must be verified.

An increase in W31 or W32 does not necessarily produce a decrease in T50 because combustion conditions, turbine work and gas mass flow may also change.

Cooling effectiveness depends on coolant temperature, pressure, flow, geometry and hot gas conditions. Gas mixing temperature is distinct from blade metal temperature.

**Rank 2 — Turbine performance maps and HPT–LPT coupling — EXPECTED**

Chunk ID: 8b482a587691485c2aab1e9967ff7c7b8fd5e8a011dbe89dee6f17d02205a043

Ranks: {'vector': 4, 'bm25': 1, 'rrf': 2, 'cross_encoder': 2}

Scores: {'rrf': 0.16233766233766234, 'cross_encoder': 5.5220417976379395}

Title: Turbine performance maps and HPT–LPT coupling

A turbine map must not be reconstructed from T50 and rotational speed alone.

## HPT–LPT coupling

**Related sensors:** T50, Nc, Nf, W31, W32, farB.

The high-pressure turbine extracts energy from the combustion gases to drive the high-pressure compressor.

The gas leaving the HPT subsequently enters the LPT in a conventional two-spool turbofan without interstage combustion.

The thermodynamic outlet conditions of the HPT therefore influence the inlet conditions of the LPT.

The LPT extracts additional energy to drive the fan and low-pressure compressor.

T50 represents the total temperature after these successive expansion processes.

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

**Rank 3 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: a36218933a0d53b7ee2d36976c2c2be18d4874cf0c9f17a363629a3bf058f2e5

Ranks: {'vector': 1, 'bm25': 3, 'rrf': 1, 'cross_encoder': 3}

Scores: {'rrf': 0.16783216783216784, 'cross_encoder': 3.5382611751556396}

Title: Turbine performance maps and HPT–LPT coupling

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

A variation in T50 cannot be uniquely attributed to one turbine because intermediate turbine temperatures and pressures are not directly available in the standard dataset.

For a simplified uncooled flow without interstage combustion, ht50 = ht_HPT_in - w_HPT - w_LPT. See EQ-TURB for expansion equations.

**Rank 4 — Turbine expansion, work and efficiency — NON-ANNOTATED**

Chunk ID: 1c1ab878e20bf0ca3db30c62b36b690e918a6349be7b2260ad61d2b63635f974

Ranks: {'vector': 8, 'bm25': 4, 'rrf': 5, 'cross_encoder': 4}

Scores: {'rrf': 0.12698412698412698, 'cross_encoder': 3.5088748931884766}

Title: Turbine expansion, work and efficiency

The actual outlet total temperature is therefore:

Tt_out = Tt_in × [1 - eta_t × (1 - (Pt_out/Pt_in)^((gamma - 1)/gamma))]

At fixed turbine inlet temperature and pressure ratio, decreasing turbine efficiency reduces the extracted specific work and increases the outlet total temperature.

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

T50 measures the LPT outlet total temperature.

T50 alone cannot determine turbine work or turbine efficiency because the corresponding turbine inlet temperature and pressure ratio are required.

Cooling flows such as W31 and W32 introduce additional mass and enthalpy terms, limiting the direct applicability of the uncooled turbine model.

## Polytropic efficiency

**Rank 5 — Low-pressure spool power balance and T24–T50 coupling — NON-ANNOTATED**

Chunk ID: 88f6a33ccef8829212e901fb9058064622dc76c8ea1e0cc507b813970c88fd3a

Ranks: {'vector': 3, 'bm25': 5, 'rrf': 4, 'cross_encoder': 5}

Scores: {'rrf': 0.14358974358974358, 'cross_encoder': 2.787046194076538}

Title: Low-pressure spool power balance and T24–T50 coupling

However, changes in fuel flow, turbine inlet conditions, mass flow and engine control may modify this relationship.

There is no universal positive or negative relationship between T24 and T50 across operating cycles.

## Shaft dynamics

A net torque imbalance changes fan speed; speed alone cannot identify driving or resisting torque. Changes in Nf can influence P15 and airflow distribution depending on maps and control. The NASA ITB architecture is an example of equilibrium power matching, not a C-MAPSS station model. See REL-DYN-TORQUE.

---

## Q050 — How can a change in HPC work demand affect LPT inlet conditions?

Category: physical_relationships
Difficulty: complex
Candidates: 42

### CROSS_ENCODER

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**HPC–HPT interaction — high-pressure spool power balance**

Chunk ID: 8c4e66f1ac767784d96ed5e8f2b3a58558e95497041f704f549256ddc291d2b0

Ranks: {'vector': 6, 'bm25': 6, 'rrf': 4, 'cross_encoder': 13}

Scores: {'rrf': 0.125, 'cross_encoder': -3.0454487800598145}

Gap to top 5: 3.0838950276374817

Title: HPC–HPT interaction — high-pressure spool power balance

A correlation between Nc and P30 does not establish a unique causal direction.

## High-pressure shaft energy balance

In a conventional two-spool turbofan, the high-pressure turbine supplies mechanical power to the high-pressure compressor.

Under steady-state operating conditions:

eta_m_HP × Power_HPT = Power_HPC + Power_accessories_HP

For simplified adiabatic component models:

Power_HPC = mass_flow_air × cp_air × (T30 - T24)

Power_HPT = mass_flow_gas × (ht_HPT_in - ht_HPT_out)

An increase in HPC power demand must be matched by the available HPT power during steady operation.

During transient operation, a mismatch between turbine torque and compressor resisting torque changes the rotational speed of the high-pressure shaft.

#### Retrieved top 5

**Rank 1 — Turbine performance maps and HPT–LPT coupling — EXPECTED**

Chunk ID: 8b482a587691485c2aab1e9967ff7c7b8fd5e8a011dbe89dee6f17d02205a043

Ranks: {'vector': 8, 'bm25': 3, 'rrf': 3, 'cross_encoder': 1}

Scores: {'rrf': 0.13247863247863248, 'cross_encoder': 2.865593910217285}

Title: Turbine performance maps and HPT–LPT coupling

A turbine map must not be reconstructed from T50 and rotational speed alone.

## HPT–LPT coupling

**Related sensors:** T50, Nc, Nf, W31, W32, farB.

The high-pressure turbine extracts energy from the combustion gases to drive the high-pressure compressor.

The gas leaving the HPT subsequently enters the LPT in a conventional two-spool turbofan without interstage combustion.

The thermodynamic outlet conditions of the HPT therefore influence the inlet conditions of the LPT.

The LPT extracts additional energy to drive the fan and low-pressure compressor.

T50 represents the total temperature after these successive expansion processes.

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

**Rank 2 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: 1da7dfec65e831bad22d8b97b3c2f8a31e8db66ef7d0f0c5888f282280486c93

Ranks: {'vector': 13, 'bm25': 15, 'rrf': 10, 'cross_encoder': 2}

Scores: {'rrf': 0.08347826086956522, 'cross_encoder': 2.608323812484741}

Title: Turbine performance maps and HPT–LPT coupling

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

When turbine flow becomes choked, corrected mass flow may become relatively insensitive to further increases in expansion ratio. This does not imply constant physical mass flow under changing inlet conditions.

The turbine operating point is coupled to compressor power demand, combustion conditions and shaft speed.

Nf and Nc provide information about the rotational speeds of the low-pressure and high-pressure spools.

T50 describes the outlet total temperature of the low-pressure turbine.

The available C-MAPSS measurements do not provide all turbine inlet conditions, expansion ratios or gas mass flows required to identify the exact turbine map operating point.

**Rank 3 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: 002d9dfe5a9462018b604dd6f9f2041624ea2a33705ff968966a6cabd8067ccb

Ranks: {'vector': 1, 'bm25': 11, 'rrf': 1, 'cross_encoder': 3}

Scores: {'rrf': 0.13852813852813853, 'cross_encoder': 1.665313482284546}

Title: Compressor pressure, temperature and isentropic efficiency

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

**Rank 4 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: a36218933a0d53b7ee2d36976c2c2be18d4874cf0c9f17a363629a3bf058f2e5

Ranks: {'vector': 10, 'bm25': 2, 'rrf': 2, 'cross_encoder': 4}

Scores: {'rrf': 0.13333333333333333, 'cross_encoder': 1.5422253608703613}

Title: Turbine performance maps and HPT–LPT coupling

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

A variation in T50 cannot be uniquely attributed to one turbine because intermediate turbine temperatures and pressures are not directly available in the standard dataset.

For a simplified uncooled flow without interstage combustion, ht50 = ht_HPT_in - w_HPT - w_LPT. See EQ-TURB for expansion equations.

**Rank 5 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 2, 'bm25': None, 'rrf': 12, 'cross_encoder': 5}

Scores: {'rrf': 0.08333333333333333, 'cross_encoder': 0.038446247577667236}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

---

## Q053 — Can I estimate HPC specific work using T24 and T30?

Category: calculations
Difficulty: intermediate
Candidates: 46

### RRF

Recall@5: 0.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Compression work, shaft power and torque**

Chunk ID: 143eb64e378424f85d45f0c6e9b5557ffef545b95fa7090a0a560caf7ba8256e

Ranks: {'vector': None, 'bm25': 4, 'rrf': 16, 'cross_encoder': 12}

Scores: {'rrf': 0.07142857142857142, 'cross_encoder': 2.284545421600342}

Gap to top 5: 0.029061624649859952

Title: Compression work, shaft power and torque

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

**Compression work, shaft power and torque**

Chunk ID: 3dcd95d7639b67461d2feaf4e0ab0ad847cbbdb89f1bc9fe675f8444d27a74d0

Ranks: {'vector': None, 'bm25': 9, 'rrf': 22, 'cross_encoder': 14}

Scores: {'rrf': 0.05263157894736842, 'cross_encoder': 1.9627431631088257}

Gap to top 5: 0.04785861713106296

Title: Compression work, shaft power and torque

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

#### Retrieved top 5

**Rank 1 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: 002d9dfe5a9462018b604dd6f9f2041624ea2a33705ff968966a6cabd8067ccb

Ranks: {'vector': 1, 'bm25': 5, 'rrf': 1, 'cross_encoder': 2}

Scores: {'rrf': 0.1575757575757576, 'cross_encoder': 5.902789115905762}

Title: Compressor pressure, temperature and isentropic efficiency

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

**Rank 2 — Compression work, shaft power and torque — NON-ANNOTATED**

Chunk ID: 7860866b2ba4673398026ae62b51c4ccde31c9376a44286142d54536fc9b6e10

Ranks: {'vector': 6, 'bm25': 2, 'rrf': 2, 'cross_encoder': 1}

Scores: {'rrf': 0.14583333333333331, 'cross_encoder': 6.238704204559326}

Title: Compression work, shaft power and torque

specific_work is proportional to N²

For constant specific heat:

Tt_out - Tt_in = specific_work/cp

An increase in rotational speed can therefore increase compressor temperature rise and pressure ratio when comparable aerodynamic conditions and efficiencies are maintained.

However, the work coefficient depends on airflow, blade geometry, incidence and operating point. The quadratic speed relationship is not a universal law for arbitrary operating conditions.

For C-MAPSS, T30 - T24 provides an approximate indicator of HPC specific compression work, while Nc describes core rotational speed.

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

**Rank 3 — Low-pressure and overall core compression — NON-ANNOTATED**

Chunk ID: 5d54eef2ca51364e4a31b87227f095de2e6cf537f45c909b6ac7e00f8ef312c5

Ranks: {'vector': 3, 'bm25': 12, 'rrf': 3, 'cross_encoder': 4}

Scores: {'rrf': 0.12237762237762238, 'cross_encoder': 3.6090545654296875}

Title: Low-pressure and overall core compression

delta_h_HPC = cp × (T30 - T24)

The low-pressure core compression contribution is:

delta_h_LP = cp × (T24 - T2)

For successive compatible total pressure stations, the overall pressure ratio is the product of the individual component pressure ratios.

If P2 is confirmed to represent the total pressure at the fan inlet, P30/P2 can be used as an overall core compression pressure ratio between these measurement stations.

It must not be interpreted as the isolated HPC pressure ratio.

A constant T2 does not require T30 to remain constant. T30 also depends on the temperature rise produced by the successive compression stages, their pressure ratios and their efficiencies.

**Rank 4 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: 1a9710a15bb1dd4334e7aca531305cebbed440d40c96ec0b1be06d61ea19267b

Ranks: {'vector': 4, 'bm25': 24, 'rrf': 4, 'cross_encoder': 13}

Scores: {'rrf': 0.10084033613445378, 'cross_encoder': 2.2154831886291504}

Title: P30 and Ps30 — HPC outlet total/static pressure

If P30 increases faster than Ps30 in relative terms, their ratio increases.

Changes in this pressure ratio may reflect changes in local flow conditions. They do not independently establish changes in mass flow rate, compressor efficiency or component health.
## Local Mach number and thermodynamic state

If P30 and Ps30 represent compatible total and static pressures at the same HPC outlet station, their ratio can be related to the local Mach number.

For a calorically perfect gas:

M = sqrt[2/(gamma - 1) × ((P30/Ps30)^((gamma - 1)/gamma) - 1)]

If T30 represents the corresponding local total temperature, the static temperature can be estimated as:

T_static = T30/[1 + (gamma - 1)/2 × M²]

The local flow velocity is:

V = M × sqrt(gamma × R × T_static)

**Rank 5 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 14, 'bm25': 7, 'rrf': 5, 'cross_encoder': 3}

Scores: {'rrf': 0.10049019607843138, 'cross_encoder': 4.2421698570251465}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

### CROSS_ENCODER

Recall@5: 0.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Compression work, shaft power and torque**

Chunk ID: 143eb64e378424f85d45f0c6e9b5557ffef545b95fa7090a0a560caf7ba8256e

Ranks: {'vector': None, 'bm25': 4, 'rrf': 16, 'cross_encoder': 12}

Scores: {'rrf': 0.07142857142857142, 'cross_encoder': 2.284545421600342}

Gap to top 5: 1.2519958019256592

Title: Compression work, shaft power and torque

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

**Compression work, shaft power and torque**

Chunk ID: 3dcd95d7639b67461d2feaf4e0ab0ad847cbbdb89f1bc9fe675f8444d27a74d0

Ranks: {'vector': None, 'bm25': 9, 'rrf': 22, 'cross_encoder': 14}

Scores: {'rrf': 0.05263157894736842, 'cross_encoder': 1.9627431631088257}

Gap to top 5: 1.5737980604171753

Title: Compression work, shaft power and torque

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

#### Retrieved top 5

**Rank 1 — Compression work, shaft power and torque — NON-ANNOTATED**

Chunk ID: 7860866b2ba4673398026ae62b51c4ccde31c9376a44286142d54536fc9b6e10

Ranks: {'vector': 6, 'bm25': 2, 'rrf': 2, 'cross_encoder': 1}

Scores: {'rrf': 0.14583333333333331, 'cross_encoder': 6.238704204559326}

Title: Compression work, shaft power and torque

specific_work is proportional to N²

For constant specific heat:

Tt_out - Tt_in = specific_work/cp

An increase in rotational speed can therefore increase compressor temperature rise and pressure ratio when comparable aerodynamic conditions and efficiencies are maintained.

However, the work coefficient depends on airflow, blade geometry, incidence and operating point. The quadratic speed relationship is not a universal law for arbitrary operating conditions.

For C-MAPSS, T30 - T24 provides an approximate indicator of HPC specific compression work, while Nc describes core rotational speed.

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

**Rank 2 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: 002d9dfe5a9462018b604dd6f9f2041624ea2a33705ff968966a6cabd8067ccb

Ranks: {'vector': 1, 'bm25': 5, 'rrf': 1, 'cross_encoder': 2}

Scores: {'rrf': 0.1575757575757576, 'cross_encoder': 5.902789115905762}

Title: Compressor pressure, temperature and isentropic efficiency

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

**Rank 3 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 14, 'bm25': 7, 'rrf': 5, 'cross_encoder': 3}

Scores: {'rrf': 0.10049019607843138, 'cross_encoder': 4.2421698570251465}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

**Rank 4 — Low-pressure and overall core compression — NON-ANNOTATED**

Chunk ID: 5d54eef2ca51364e4a31b87227f095de2e6cf537f45c909b6ac7e00f8ef312c5

Ranks: {'vector': 3, 'bm25': 12, 'rrf': 3, 'cross_encoder': 4}

Scores: {'rrf': 0.12237762237762238, 'cross_encoder': 3.6090545654296875}

Title: Low-pressure and overall core compression

delta_h_HPC = cp × (T30 - T24)

The low-pressure core compression contribution is:

delta_h_LP = cp × (T24 - T2)

For successive compatible total pressure stations, the overall pressure ratio is the product of the individual component pressure ratios.

If P2 is confirmed to represent the total pressure at the fan inlet, P30/P2 can be used as an overall core compression pressure ratio between these measurement stations.

It must not be interpreted as the isolated HPC pressure ratio.

A constant T2 does not require T30 to remain constant. T30 also depends on the temperature rise produced by the successive compression stages, their pressure ratios and their efficiencies.

**Rank 5 — High-pressure compressor (HPC) — compresseur haute pression — NON-ANNOTATED**

Chunk ID: 91371c0eb5060059b17908b39d233a102ceb42d5f81a0c3f48fc4d21a498d7b3

Ranks: {'vector': 16, 'bm25': 10, 'rrf': 8, 'cross_encoder': 5}

Scores: {'rrf': 0.08846153846153847, 'cross_encoder': 3.536541223526001}

Title: High-pressure compressor (HPC) — compresseur haute pression

# High-pressure compressor (HPC) — compresseur haute pression

The HPC increases core-flow total pressure before combustion by receiving mechanical work from the high-pressure spool. The associated C-MAPSS outlet variables are T30 (total temperature), P30 (total pressure), Ps30 (static pressure). T24 describes LPC outlet total temperature; Nc and NRc describe core speed and corrected core speed, respectively.

Relevant physical principles: steady-flow energy balance, compressible flow, isentropic and polytropic compression, shaft power balance. See EQ-COMP, EQ-TOTAL, EQ-COMP, REL-P30-PS30, REL-HP. A rising T30 at unchanged T24 is not a unique signature of HPC degradation. Inlet total pressure, mass flow, operating point and efficiency must be considered.

---

## Q061 — Can I calculate HPC isentropic efficiency using the available sensors?

Category: calculations
Difficulty: complex
Candidates: 41

### RRF

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Compressor pressure, temperature and isentropic efficiency**

Chunk ID: 97648f191c61f4804c0abd030090f00b525289b1e20b086cc542cc20e14d3e9c

Ranks: {'vector': 19, 'bm25': 6, 'rrf': 7, 'cross_encoder': 6}

Scores: {'rrf': 0.09698275862068965, 'cross_encoder': -3.233762264251709}

Gap to top 5: 0.027077391755250188

Title: Compressor pressure, temperature and isentropic efficiency

# Compressor pressure, temperature and isentropic efficiency

Compression increases the total pressure and total enthalpy of the working fluid through mechanical work input.

For an isentropic compression of a calorically perfect gas:

Tt_out_s/Tt_in = (Pt_out/Pt_in)^((gamma - 1)/gamma)

The actual compressor isentropic efficiency is:

eta_c = (Tt_out_s - Tt_in)/(Tt_out - Tt_in)

Combining these equations gives:

Tt_out = Tt_in × [1 + (pi_c^((gamma - 1)/gamma) - 1)/eta_c]

where pi_c = Pt_out/Pt_in.

At constant inlet temperature and efficiency, increasing the compressor pressure ratio increases its outlet total temperature.

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

#### Retrieved top 5

**Rank 1 — Compressor pressure, temperature and isentropic efficiency — EXPECTED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 3.5913541316986084}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

**Rank 2 — Turbofan thrust and specific fuel consumption — poussée et consommation spécifique — NON-ANNOTATED**

Chunk ID: 638a36f824921d76d461d2fecf8cb88f1d4a84975591957fc605ee47b957dd9c

Ranks: {'vector': 2, 'bm25': 2, 'rrf': 2, 'cross_encoder': 3}

Scores: {'rrf': 0.16666666666666666, 'cross_encoder': -1.1399894952774048}

Title: Turbofan thrust and specific fuel consumption — poussée et consommation spécifique

These efficiencies must not be confused with the isentropic efficiencies of individual compressors and turbines.

The standard C-MAPSS sensor set does not directly provide all the thrust, flight velocity and fuel energy information required to calculate these engine-level performance quantities.

**Rank 3 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: b93834489c0110ef2f5dedf0583cfabce386f7c5ac93865ab6b4cb57d36945e4

Ranks: {'vector': 4, 'bm25': 3, 'rrf': 3, 'cross_encoder': 2}

Scores: {'rrf': 0.14835164835164835, 'cross_encoder': -0.923643171787262}

Title: HPC–HPT interaction — high-pressure spool power balance

# HPC–HPT interaction — high-pressure spool power balance

Documented coupling — Cihangir et al. use a high-pressure spool power balance to calculate turbine outlet conditions in a parametric turbofan cycle (S05, PDF p.4, §3.6, Eq.11). The HPT drives the HPC; the balance includes shaft mechanical efficiency. This is an equilibrium relationship, not a prediction of core speed Nc during a transient. See REL-DYN-TORQUE for the documented transient mechanism.

## Core speed and high-pressure spool dynamics

**Related sensors:** Nc, NRc, T24, T30, P30, Ps30, farB.

The HPT and HPC are mechanically coupled through the high-pressure shaft.

The rotational acceleration of the high-pressure spool depends on the difference between turbine driving torque and compressor resisting torque:

**Rank 4 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: 002d9dfe5a9462018b604dd6f9f2041624ea2a33705ff968966a6cabd8067ccb

Ranks: {'vector': 3, 'bm25': 10, 'rrf': 4, 'cross_encoder': 4}

Scores: {'rrf': 0.12692307692307692, 'cross_encoder': -1.1808929443359375}

Title: Compressor pressure, temperature and isentropic efficiency

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

**Rank 5 — Turbine expansion, work and efficiency — NON-ANNOTATED**

Chunk ID: e2d15c15c4b20e9d5b172ac2e18b081a22b2f4c0882baade15a64fc0382a67f3

Ranks: {'vector': 9, 'bm25': 4, 'rrf': 5, 'cross_encoder': 15}

Scores: {'rrf': 0.12406015037593984, 'cross_encoder': -6.5249834060668945}

Title: Turbine expansion, work and efficiency

# Turbine expansion, work and efficiency

A gas turbine extracts mechanical work from a high-temperature gas stream through expansion.

For a steady, adiabatic, uncooled turbine:

w_t = ht_in - ht_out

Using constant specific heat:

w_t = cp_gas × (Tt_in - Tt_out)

The power extracted from the gas stream is:

Power_t = mass_flow_gas × w_t

For isentropic expansion of a calorically perfect gas:

Tt_out_s/Tt_in = (Pt_out/Pt_in)^((gamma - 1)/gamma)

The turbine isentropic efficiency is:

eta_t = (Tt_in - Tt_out)/(Tt_in - Tt_out_s)

The actual outlet total temperature is therefore:

Tt_out = Tt_in × [1 - eta_t × (1 - (Pt_out/Pt_in)^((gamma - 1)/gamma))]

### CROSS_ENCODER

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Compressor pressure, temperature and isentropic efficiency**

Chunk ID: 97648f191c61f4804c0abd030090f00b525289b1e20b086cc542cc20e14d3e9c

Ranks: {'vector': 19, 'bm25': 6, 'rrf': 7, 'cross_encoder': 6}

Scores: {'rrf': 0.09698275862068965, 'cross_encoder': -3.233762264251709}

Gap to top 5: 0.0627901554107666

Title: Compressor pressure, temperature and isentropic efficiency

# Compressor pressure, temperature and isentropic efficiency

Compression increases the total pressure and total enthalpy of the working fluid through mechanical work input.

For an isentropic compression of a calorically perfect gas:

Tt_out_s/Tt_in = (Pt_out/Pt_in)^((gamma - 1)/gamma)

The actual compressor isentropic efficiency is:

eta_c = (Tt_out_s - Tt_in)/(Tt_out - Tt_in)

Combining these equations gives:

Tt_out = Tt_in × [1 + (pi_c^((gamma - 1)/gamma) - 1)/eta_c]

where pi_c = Pt_out/Pt_in.

At constant inlet temperature and efficiency, increasing the compressor pressure ratio increases its outlet total temperature.

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

#### Retrieved top 5

**Rank 1 — Compressor pressure, temperature and isentropic efficiency — EXPECTED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 3.5913541316986084}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

**Rank 2 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: b93834489c0110ef2f5dedf0583cfabce386f7c5ac93865ab6b4cb57d36945e4

Ranks: {'vector': 4, 'bm25': 3, 'rrf': 3, 'cross_encoder': 2}

Scores: {'rrf': 0.14835164835164835, 'cross_encoder': -0.923643171787262}

Title: HPC–HPT interaction — high-pressure spool power balance

# HPC–HPT interaction — high-pressure spool power balance

Documented coupling — Cihangir et al. use a high-pressure spool power balance to calculate turbine outlet conditions in a parametric turbofan cycle (S05, PDF p.4, §3.6, Eq.11). The HPT drives the HPC; the balance includes shaft mechanical efficiency. This is an equilibrium relationship, not a prediction of core speed Nc during a transient. See REL-DYN-TORQUE for the documented transient mechanism.

## Core speed and high-pressure spool dynamics

**Related sensors:** Nc, NRc, T24, T30, P30, Ps30, farB.

The HPT and HPC are mechanically coupled through the high-pressure shaft.

The rotational acceleration of the high-pressure spool depends on the difference between turbine driving torque and compressor resisting torque:

**Rank 3 — Turbofan thrust and specific fuel consumption — poussée et consommation spécifique — NON-ANNOTATED**

Chunk ID: 638a36f824921d76d461d2fecf8cb88f1d4a84975591957fc605ee47b957dd9c

Ranks: {'vector': 2, 'bm25': 2, 'rrf': 2, 'cross_encoder': 3}

Scores: {'rrf': 0.16666666666666666, 'cross_encoder': -1.1399894952774048}

Title: Turbofan thrust and specific fuel consumption — poussée et consommation spécifique

These efficiencies must not be confused with the isentropic efficiencies of individual compressors and turbines.

The standard C-MAPSS sensor set does not directly provide all the thrust, flight velocity and fuel energy information required to calculate these engine-level performance quantities.

**Rank 4 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: 002d9dfe5a9462018b604dd6f9f2041624ea2a33705ff968966a6cabd8067ccb

Ranks: {'vector': 3, 'bm25': 10, 'rrf': 4, 'cross_encoder': 4}

Scores: {'rrf': 0.12692307692307692, 'cross_encoder': -1.1808929443359375}

Title: Compressor pressure, temperature and isentropic efficiency

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

**Rank 5 — Thermodynamic cycle of a turbofan engine — NON-ANNOTATED**

Chunk ID: 35a63b6406b8328ab4e9c9c0661d181509dcd159a6852ac28bc4eaca56206b74

Ranks: {'vector': 22, 'bm25': 21, 'rrf': 19, 'cross_encoder': 5}

Scores: {'rrf': 0.06350806451612903, 'cross_encoder': -3.1709721088409424}

Title: Thermodynamic cycle of a turbofan engine

In the ideal Brayton cycle, compression and expansion are isentropic, while heat addition occurs at constant pressure. In a real engine, compression and expansion involve irreversible losses, and combustion produces a total pressure loss.

In the C-MAPSS sensor nomenclature:

- T2 represents the fan inlet total temperature.
- T24 represents the LPC outlet total temperature.
- T30 represents the HPC outlet total temperature.
- T50 represents the LPT outlet total temperature.

T30 is normally higher than T24 during powered compression. The combustion outlet temperature is higher than the compressor outlet temperature during normal heat addition. The turbine outlet temperature is lower than the turbine inlet temperature during work extraction.

---

## Q067 — Does a nearly constant P15 imply stable fan efficiency?

Category: statistical_interpretation
Difficulty: intermediate
Candidates: 43

### RRF

Recall@5: 66.67%
Candidate recall: 100.00%

#### Expected chunks missed

**Compressor operating maps and operating conditions**

Chunk ID: ec66d6b08c987b77d70e63a97867f1ac9f5f208efd578e9249dbae3155c1a906

Ranks: {'vector': None, 'bm25': 16, 'rrf': 26, 'cross_encoder': 39}

Scores: {'rrf': 0.038461538461538464, 'cross_encoder': -10.388727188110352}

Gap to top 5: 0.07935455349248452

Title: Compressor operating maps and operating conditions

# Compressor operating maps and operating conditions

Compressor performance depends on rotational speed, airflow, pressure ratio, inlet thermodynamic conditions and component geometry.

A compressor map represents the relationships between compressor pressure ratio, mass flow rate, rotational speed and efficiency.

Compressor maps commonly contain:

- Constant-speed lines.
- Efficiency contours.
- A surge boundary.
- A high-flow or choking region.
- An operating line.

The operating point results from the matching of the compressor with the other engine components and the control system.

At a given rotational speed, different mass flow rates can correspond to different pressure ratios and efficiencies.

#### Retrieved top 5

**Rank 1 — BPR — Bypass ratio — NON-ANNOTATED**

Chunk ID: 84819844ef1bd795ea42f364f2d7a2acfb44af897e1683126d0c36f06a6de827

Ranks: {'vector': 3, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.16783216783216784, 'cross_encoder': 1.4085676670074463}

Title: BPR — Bypass ratio

An increasing bypass ratio may result from increasing bypass airflow, decreasing core airflow, or simultaneous changes in both.

Fan operating conditions influence the distribution of airflow between the bypass duct and engine core.

P15 represents total pressure in the bypass duct, but it does not directly measure bypass mass flow rate.

An increase in P15 does not necessarily imply an increase in BPR.

Bypass ratio variations within one engine must be distinguished from design comparisons between engines with different nominal bypass ratios.

**Rank 2 — Low-pressure and overall core compression — EXPECTED**

Chunk ID: 605402721d383718baaaa2d481e688c49cf77aa220323191c37abfc28aca27a5

Ranks: {'vector': 2, 'bm25': 9, 'rrf': 2, 'cross_encoder': 4}

Scores: {'rrf': 0.13596491228070173, 'cross_encoder': 0.20509609580039978}

Title: Low-pressure and overall core compression

These relationships describe the thermodynamic state changes along the core flow path. They do not directly determine the cause of temporal variations.

## Low-pressure core and bypass paths

The fan processes core and bypass air; LPC further compresses core air. T24 - T2 includes fan core compression and is not the LPC rise alone. P15 is bypass duct total pressure, not LPC outlet pressure. T24/T2 and P15/P2 need not describe the same process and cannot generally yield exact efficiency. At comparable ratios and efficiencies, warmer inlet air raises downstream temperature. Ambient conditions affect corrected speed and operating points. See EQ-COMP and EQ-COMP-WORK.

**Rank 3 — Fan — operation and tip speed — EXPECTED**

Chunk ID: 5aa47a0d1fcc0fa1ecd26298c867def60e2b4d3222520fd050559a6a119add15

Ranks: {'vector': 4, 'bm25': 6, 'rrf': 3, 'cross_encoder': 9}

Scores: {'rrf': 0.13392857142857142, 'cross_encoder': -3.1098685264587402}

Title: Fan — operation and tip speed

# Fan — operation and tip speed

The fan transfers mechanical work to the air. Bypass ratio (BPR) is the bypass mass flow divided by core mass flow. Fan pressure ratio is a total-pressure ratio across the fan. In a conventional two-spool architecture, the low-pressure turbine drives the fan and LPC; a geared configuration permits different rotational speeds.

C-MAPSS candidate variables: Nf, NRf, Nf_dmd, PCNfR_dmd, T2, P2, P15, BPR. P15 is bypass-duct total pressure, not necessarily the exact fan exit station. A change in Nf does not determine BPR or thrust without operating conditions and component maps. See REL-LP.

## Fan geometry and speed

**Rank 4 — Engine inlet thermodynamic conditions — NON-ANNOTATED**

Chunk ID: 714a4ffd6c0b080929322b8a48d43c016045d0f2d0c14863746b5e53e2671673

Ranks: {'vector': 6, 'bm25': 4, 'rrf': 4, 'cross_encoder': 3}

Scores: {'rrf': 0.13392857142857142, 'cross_encoder': 0.7004640698432922}

Title: Engine inlet thermodynamic conditions

Real inlet losses reduce total pressure recovery without necessarily producing a significant change in total temperature.

T2 measures the total temperature at the fan inlet. It therefore depends on the incoming atmospheric temperature and the kinetic energy of the incoming airflow.

P2 represents the fan inlet pressure. Its exact static or total pressure convention must be verified before applying stagnation pressure equations.

Constant T2 and P2 measurements indicate stable recorded inlet quantities. They do not establish that shaft speeds, fuel flow, internal pressure ratios or component efficiencies remain constant.

Inlet temperature is also relevant to the interpretation of corrected rotational speeds.

**Rank 5 — Compressor operating maps and operating conditions — NON-ANNOTATED**

Chunk ID: 8773f5aba19cbfd438d4accea8fc43c913f4b5d5496582681650d4ce601343d5

Ranks: {'vector': 19, 'bm25': 2, 'rrf': 5, 'cross_encoder': 5}

Scores: {'rrf': 0.11781609195402298, 'cross_encoder': -1.1896244287490845}

Title: Compressor operating maps and operating conditions

Therefore, constant corrected speed does not imply constant pressure ratio, temperature rise, efficiency or specific work.

Similarly, an increase in corrected speed does not establish a unique increase in outlet pressure without information about the corresponding operating point.

For the HPC, interpreting relationships between NRc, P30 and T30 requires knowledge of inlet conditions, corrected airflow and compressor performance characteristics.

### CROSS_ENCODER

Recall@5: 33.33%
Candidate recall: 100.00%

#### Expected chunks missed

**Fan — operation and tip speed**

Chunk ID: 5aa47a0d1fcc0fa1ecd26298c867def60e2b4d3222520fd050559a6a119add15

Ranks: {'vector': 4, 'bm25': 6, 'rrf': 3, 'cross_encoder': 9}

Scores: {'rrf': 0.13392857142857142, 'cross_encoder': -3.1098685264587402}

Gap to top 5: 1.9202440977096558

Title: Fan — operation and tip speed

# Fan — operation and tip speed

The fan transfers mechanical work to the air. Bypass ratio (BPR) is the bypass mass flow divided by core mass flow. Fan pressure ratio is a total-pressure ratio across the fan. In a conventional two-spool architecture, the low-pressure turbine drives the fan and LPC; a geared configuration permits different rotational speeds.

C-MAPSS candidate variables: Nf, NRf, Nf_dmd, PCNfR_dmd, T2, P2, P15, BPR. P15 is bypass-duct total pressure, not necessarily the exact fan exit station. A change in Nf does not determine BPR or thrust without operating conditions and component maps. See REL-LP.

## Fan geometry and speed

**Compressor operating maps and operating conditions**

Chunk ID: ec66d6b08c987b77d70e63a97867f1ac9f5f208efd578e9249dbae3155c1a906

Ranks: {'vector': None, 'bm25': 16, 'rrf': 26, 'cross_encoder': 39}

Scores: {'rrf': 0.038461538461538464, 'cross_encoder': -10.388727188110352}

Gap to top 5: 9.199102759361267

Title: Compressor operating maps and operating conditions

# Compressor operating maps and operating conditions

Compressor performance depends on rotational speed, airflow, pressure ratio, inlet thermodynamic conditions and component geometry.

A compressor map represents the relationships between compressor pressure ratio, mass flow rate, rotational speed and efficiency.

Compressor maps commonly contain:

- Constant-speed lines.
- Efficiency contours.
- A surge boundary.
- A high-flow or choking region.
- An operating line.

The operating point results from the matching of the compressor with the other engine components and the control system.

At a given rotational speed, different mass flow rates can correspond to different pressure ratios and efficiencies.

#### Retrieved top 5

**Rank 1 — BPR — Bypass ratio — NON-ANNOTATED**

Chunk ID: 84819844ef1bd795ea42f364f2d7a2acfb44af897e1683126d0c36f06a6de827

Ranks: {'vector': 3, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.16783216783216784, 'cross_encoder': 1.4085676670074463}

Title: BPR — Bypass ratio

An increasing bypass ratio may result from increasing bypass airflow, decreasing core airflow, or simultaneous changes in both.

Fan operating conditions influence the distribution of airflow between the bypass duct and engine core.

P15 represents total pressure in the bypass duct, but it does not directly measure bypass mass flow rate.

An increase in P15 does not necessarily imply an increase in BPR.

Bypass ratio variations within one engine must be distinguished from design comparisons between engines with different nominal bypass ratios.

**Rank 2 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 9, 'bm25': 7, 'rrf': 7, 'cross_encoder': 2}

Scores: {'rrf': 0.11145510835913312, 'cross_encoder': 0.756415605545044}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

**Rank 3 — Engine inlet thermodynamic conditions — NON-ANNOTATED**

Chunk ID: 714a4ffd6c0b080929322b8a48d43c016045d0f2d0c14863746b5e53e2671673

Ranks: {'vector': 6, 'bm25': 4, 'rrf': 4, 'cross_encoder': 3}

Scores: {'rrf': 0.13392857142857142, 'cross_encoder': 0.7004640698432922}

Title: Engine inlet thermodynamic conditions

Real inlet losses reduce total pressure recovery without necessarily producing a significant change in total temperature.

T2 measures the total temperature at the fan inlet. It therefore depends on the incoming atmospheric temperature and the kinetic energy of the incoming airflow.

P2 represents the fan inlet pressure. Its exact static or total pressure convention must be verified before applying stagnation pressure equations.

Constant T2 and P2 measurements indicate stable recorded inlet quantities. They do not establish that shaft speeds, fuel flow, internal pressure ratios or component efficiencies remain constant.

Inlet temperature is also relevant to the interpretation of corrected rotational speeds.

**Rank 4 — Low-pressure and overall core compression — EXPECTED**

Chunk ID: 605402721d383718baaaa2d481e688c49cf77aa220323191c37abfc28aca27a5

Ranks: {'vector': 2, 'bm25': 9, 'rrf': 2, 'cross_encoder': 4}

Scores: {'rrf': 0.13596491228070173, 'cross_encoder': 0.20509609580039978}

Title: Low-pressure and overall core compression

These relationships describe the thermodynamic state changes along the core flow path. They do not directly determine the cause of temporal variations.

## Low-pressure core and bypass paths

The fan processes core and bypass air; LPC further compresses core air. T24 - T2 includes fan core compression and is not the LPC rise alone. P15 is bypass duct total pressure, not LPC outlet pressure. T24/T2 and P15/P2 need not describe the same process and cannot generally yield exact efficiency. At comparable ratios and efficiencies, warmer inlet air raises downstream temperature. Ambient conditions affect corrected speed and operating points. See EQ-COMP and EQ-COMP-WORK.

**Rank 5 — Compressor operating maps and operating conditions — NON-ANNOTATED**

Chunk ID: 8773f5aba19cbfd438d4accea8fc43c913f4b5d5496582681650d4ce601343d5

Ranks: {'vector': 19, 'bm25': 2, 'rrf': 5, 'cross_encoder': 5}

Scores: {'rrf': 0.11781609195402298, 'cross_encoder': -1.1896244287490845}

Title: Compressor operating maps and operating conditions

Therefore, constant corrected speed does not imply constant pressure ratio, temperature rise, efficiency or specific work.

Similarly, an increase in corrected speed does not establish a unique increase in outlet pressure without information about the corresponding operating point.

For the HPC, interpreting relationships between NRc, P30 and T30 requires knowledge of inlet conditions, corrected airflow and compressor performance characteristics.

---

## Q068 — Can a larger variance in T50 than T24 identify a faulty turbine?

Category: statistical_interpretation
Difficulty: intermediate
Candidates: 43

### RRF

Recall@5: 33.33%
Candidate recall: 100.00%

#### Expected chunks missed

**Low-pressure turbine (LPT) — turbine basse pression**

Chunk ID: 858ce0a5eeefd68e9b342e28beecf9e3f66993e6cbf675be766dc1994746fd6b

Ranks: {'vector': 8, 'bm25': None, 'rrf': 18, 'cross_encoder': 10}

Scores: {'rrf': 0.05555555555555555, 'cross_encoder': -1.9950480461120605}

Gap to top 5: 0.06132756132756133

Title: Low-pressure turbine (LPT) — turbine basse pression

# Low-pressure turbine (LPT) — turbine basse pression

The LPT supplies mechanical work to the fan and LPC in the conventional two-spool model. T50 is total temperature at LPT outlet; W32 is LPT coolant bleed. T50 is downstream of combustion and turbine expansion, so its trend depends on upstream gas temperature, expansion, flow, cooling and operating point. It does not isolate LPT efficiency. See REL-LP and EQ-TURB.

**Sensor trend — linear temporal regression and drift**

Chunk ID: 8b7623e55d9013d1501ac1e887c344a9e75d4f7bf37cdb313346f3eb0a0d7794

Ranks: {'vector': 29, 'bm25': 6, 'rrf': 12, 'cross_encoder': 16}

Scores: {'rrf': 0.08814102564102563, 'cross_encoder': -3.0582022666931152}

Gap to top 5: 0.028742091242091247

Title: Sensor trend — linear temporal regression and drift

A temporal trend describes the evolution of a variable at a given station over successive observations.

For example, T30 being higher than T24 is consistent with normal compression. However, an increasing T30 over successive engine cycles requires a separate explanation.

Changes in operating conditions, component efficiency, airflow, engine control and measurement errors can produce temporal trends.

Steady-state thermodynamic equations provide conditional interpretation mechanisms but do not independently predict the direction of long-term sensor trends.

Sensor trends should be compared under similar operating conditions whenever possible.

#### Retrieved top 5

**Rank 1 — Turbine performance maps and HPT–LPT coupling — EXPECTED**

Chunk ID: a36218933a0d53b7ee2d36976c2c2be18d4874cf0c9f17a363629a3bf058f2e5

Ranks: {'vector': 1, 'bm25': 4, 'rrf': 1, 'cross_encoder': 2}

Scores: {'rrf': 0.16233766233766234, 'cross_encoder': 1.1196019649505615}

Title: Turbine performance maps and HPT–LPT coupling

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

A variation in T50 cannot be uniquely attributed to one turbine because intermediate turbine temperatures and pressures are not directly available in the standard dataset.

For a simplified uncooled flow without interstage combustion, ht50 = ht_HPT_in - w_HPT - w_LPT. See EQ-TURB for expansion equations.

**Rank 2 — Low-pressure spool power balance and T24–T50 coupling — NON-ANNOTATED**

Chunk ID: 88f6a33ccef8829212e901fb9058064622dc76c8ea1e0cc507b813970c88fd3a

Ranks: {'vector': 2, 'bm25': 3, 'rrf': 2, 'cross_encoder': 1}

Scores: {'rrf': 0.16025641025641024, 'cross_encoder': 2.110666513442993}

Title: Low-pressure spool power balance and T24–T50 coupling

However, changes in fuel flow, turbine inlet conditions, mass flow and engine control may modify this relationship.

There is no universal positive or negative relationship between T24 and T50 across operating cycles.

## Shaft dynamics

A net torque imbalance changes fan speed; speed alone cannot identify driving or resisting torque. Changes in Nf can influence P15 and airflow distribution depending on maps and control. The NASA ITB architecture is an example of equilibrium power matching, not a C-MAPSS station model. See REL-DYN-TORQUE.

**Rank 3 — Mean, variance and moving average — interprétation des moyennes — NON-ANNOTATED**

Chunk ID: da50a7e3443e346a4d491bbd7ea2e1a367f9469d808cd633cb26519c7d1c7d4a

Ranks: {'vector': 7, 'bm25': 2, 'rrf': 3, 'cross_encoder': 30}

Scores: {'rrf': 0.14215686274509803, 'cross_encoder': -10.083694458007812}

Title: Mean, variance and moving average — interprétation des moyennes

# Mean, variance and moving average — interprétation des moyennes

Documented observation — Lacaille describes an N2 tachometer acquisition-chain intermittency on a turbofan test bench: short grounding periods in the analog signal result in lower computed speed and increased variance. The author also describes a small decrease in mean and increased variance as possible precursors to intermittency (S11, PDF p.2, Fig.3 and surrounding text). This is a specific sensor fault example, not a general core-speed degradation signature.

**Rank 4 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: 8b482a587691485c2aab1e9967ff7c7b8fd5e8a011dbe89dee6f17d02205a043

Ranks: {'vector': 5, 'bm25': 8, 'rrf': 4, 'cross_encoder': 8}

Scores: {'rrf': 0.12222222222222222, 'cross_encoder': -1.7375611066818237}

Title: Turbine performance maps and HPT–LPT coupling

A turbine map must not be reconstructed from T50 and rotational speed alone.

## HPT–LPT coupling

**Related sensors:** T50, Nc, Nf, W31, W32, farB.

The high-pressure turbine extracts energy from the combustion gases to drive the high-pressure compressor.

The gas leaving the HPT subsequently enters the LPT in a conventional two-spool turbofan without interstage combustion.

The thermodynamic outlet conditions of the HPT therefore influence the inlet conditions of the LPT.

The LPT extracts additional energy to drive the fan and low-pressure compressor.

T50 represents the total temperature after these successive expansion processes.

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

**Rank 5 — Turbine cooling, bleed extraction and mixing — NON-ANNOTATED**

Chunk ID: 9af2cb9117cd2d17abd964fec470d07ce8425fdab1ff1c389c30893d6f5d546b

Ranks: {'vector': 4, 'bm25': 12, 'rrf': 5, 'cross_encoder': 6}

Scores: {'rrf': 0.11688311688311688, 'cross_encoder': -0.5208473205566406}

Title: Turbine cooling, bleed extraction and mixing

htBleed represents a bleed enthalpy quantity whose exact measurement convention must be verified.

An increase in W31 or W32 does not necessarily produce a decrease in T50 because combustion conditions, turbine work and gas mass flow may also change.

Cooling effectiveness depends on coolant temperature, pressure, flow, geometry and hot gas conditions. Gas mixing temperature is distinct from blade metal temperature.

### CROSS_ENCODER

Recall@5: 33.33%
Candidate recall: 100.00%

#### Expected chunks missed

**Low-pressure turbine (LPT) — turbine basse pression**

Chunk ID: 858ce0a5eeefd68e9b342e28beecf9e3f66993e6cbf675be766dc1994746fd6b

Ranks: {'vector': 8, 'bm25': None, 'rrf': 18, 'cross_encoder': 10}

Scores: {'rrf': 0.05555555555555555, 'cross_encoder': -1.9950480461120605}

Gap to top 5: 1.5476919412612915

Title: Low-pressure turbine (LPT) — turbine basse pression

# Low-pressure turbine (LPT) — turbine basse pression

The LPT supplies mechanical work to the fan and LPC in the conventional two-spool model. T50 is total temperature at LPT outlet; W32 is LPT coolant bleed. T50 is downstream of combustion and turbine expansion, so its trend depends on upstream gas temperature, expansion, flow, cooling and operating point. It does not isolate LPT efficiency. See REL-LP and EQ-TURB.

**Sensor trend — linear temporal regression and drift**

Chunk ID: 8b7623e55d9013d1501ac1e887c344a9e75d4f7bf37cdb313346f3eb0a0d7794

Ranks: {'vector': 29, 'bm25': 6, 'rrf': 12, 'cross_encoder': 16}

Scores: {'rrf': 0.08814102564102563, 'cross_encoder': -3.0582022666931152}

Gap to top 5: 2.610846161842346

Title: Sensor trend — linear temporal regression and drift

A temporal trend describes the evolution of a variable at a given station over successive observations.

For example, T30 being higher than T24 is consistent with normal compression. However, an increasing T30 over successive engine cycles requires a separate explanation.

Changes in operating conditions, component efficiency, airflow, engine control and measurement errors can produce temporal trends.

Steady-state thermodynamic equations provide conditional interpretation mechanisms but do not independently predict the direction of long-term sensor trends.

Sensor trends should be compared under similar operating conditions whenever possible.

#### Retrieved top 5

**Rank 1 — Low-pressure spool power balance and T24–T50 coupling — NON-ANNOTATED**

Chunk ID: 88f6a33ccef8829212e901fb9058064622dc76c8ea1e0cc507b813970c88fd3a

Ranks: {'vector': 2, 'bm25': 3, 'rrf': 2, 'cross_encoder': 1}

Scores: {'rrf': 0.16025641025641024, 'cross_encoder': 2.110666513442993}

Title: Low-pressure spool power balance and T24–T50 coupling

However, changes in fuel flow, turbine inlet conditions, mass flow and engine control may modify this relationship.

There is no universal positive or negative relationship between T24 and T50 across operating cycles.

## Shaft dynamics

A net torque imbalance changes fan speed; speed alone cannot identify driving or resisting torque. Changes in Nf can influence P15 and airflow distribution depending on maps and control. The NASA ITB architecture is an example of equilibrium power matching, not a C-MAPSS station model. See REL-DYN-TORQUE.

**Rank 2 — Turbine performance maps and HPT–LPT coupling — EXPECTED**

Chunk ID: a36218933a0d53b7ee2d36976c2c2be18d4874cf0c9f17a363629a3bf058f2e5

Ranks: {'vector': 1, 'bm25': 4, 'rrf': 1, 'cross_encoder': 2}

Scores: {'rrf': 0.16233766233766234, 'cross_encoder': 1.1196019649505615}

Title: Turbine performance maps and HPT–LPT coupling

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

A variation in T50 cannot be uniquely attributed to one turbine because intermediate turbine temperatures and pressures are not directly available in the standard dataset.

For a simplified uncooled flow without interstage combustion, ht50 = ht_HPT_in - w_HPT - w_LPT. See EQ-TURB for expansion equations.

**Rank 3 — Low-pressure spool power balance and T24–T50 coupling — NON-ANNOTATED**

Chunk ID: b124d4b8fcbc0e70cf336dc73586f60a01abd8975e22d8e92862b115552c8414

Ranks: {'vector': 14, 'bm25': 10, 'rrf': 9, 'cross_encoder': 3}

Scores: {'rrf': 0.09166666666666667, 'cross_encoder': 0.1691448986530304}

Title: Low-pressure spool power balance and T24–T50 coupling

# Low-pressure spool power balance and T24–T50 coupling

In a conventional direct-drive two-spool turbofan, the low-pressure turbine supplies mechanical power to the fan and low-pressure compressor through the low-pressure shaft.

T24 represents the LPC outlet total temperature, while T50 represents the LPT outlet total temperature.

The steady-state low-pressure shaft power balance can be expressed as:

eta_m × Power_LPT = Power_fan + Power_LPC + Power_accessories

where eta_m represents the mechanical transmission efficiency.

The low-pressure turbine power is approximately:

Power_LPT = mass_flow_gas × (ht_LPT_in - ht50)

The fan power depends on the airflow processed by the fan and its specific enthalpy increase.

**Rank 4 — Thermodynamic cycle of a turbofan engine — NON-ANNOTATED**

Chunk ID: 35a63b6406b8328ab4e9c9c0661d181509dcd159a6852ac28bc4eaca56206b74

Ranks: {'vector': None, 'bm25': 1, 'rrf': 10, 'cross_encoder': 4}

Scores: {'rrf': 0.09090909090909091, 'cross_encoder': -0.16253751516342163}

Title: Thermodynamic cycle of a turbofan engine

In the ideal Brayton cycle, compression and expansion are isentropic, while heat addition occurs at constant pressure. In a real engine, compression and expansion involve irreversible losses, and combustion produces a total pressure loss.

In the C-MAPSS sensor nomenclature:

- T2 represents the fan inlet total temperature.
- T24 represents the LPC outlet total temperature.
- T30 represents the HPC outlet total temperature.
- T50 represents the LPT outlet total temperature.

T30 is normally higher than T24 during powered compression. The combustion outlet temperature is higher than the compressor outlet temperature during normal heat addition. The turbine outlet temperature is lower than the turbine inlet temperature during work extraction.

**Rank 5 — Turbine expansion, work and efficiency — NON-ANNOTATED**

Chunk ID: 1c1ab878e20bf0ca3db30c62b36b690e918a6349be7b2260ad61d2b63635f974

Ranks: {'vector': 3, 'bm25': None, 'rrf': 14, 'cross_encoder': 5}

Scores: {'rrf': 0.07692307692307693, 'cross_encoder': -0.44735610485076904}

Title: Turbine expansion, work and efficiency

The actual outlet total temperature is therefore:

Tt_out = Tt_in × [1 - eta_t × (1 - (Pt_out/Pt_in)^((gamma - 1)/gamma))]

At fixed turbine inlet temperature and pressure ratio, decreasing turbine efficiency reduces the extracted specific work and increases the outlet total temperature.

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

T50 measures the LPT outlet total temperature.

T50 alone cannot determine turbine work or turbine efficiency because the corresponding turbine inlet temperature and pressure ratio are required.

Cooling flows such as W31 and W32 introduce additional mass and enthalpy terms, limiting the direct applicability of the uncooled turbine model.

## Polytropic efficiency

---

## Q077 — What could explain simultaneous increases in Nc and T30?

Category: statistical_interpretation
Difficulty: complex
Candidates: 50

### RRF

Recall@5: 0.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Compressor operating maps and operating conditions**

Chunk ID: 3c0e7da57789a186cae5b4e1add24be48551799b571803db46e24c9b09f2b5a2

Ranks: {'vector': None, 'bm25': 22, 'rrf': 39, 'cross_encoder': 17}

Scores: {'rrf': 0.03125, 'cross_encoder': -3.7171645164489746}

Gap to top 5: 0.06683612440191387

Title: Compressor operating maps and operating conditions

At a given rotational speed, different mass flow rates can correspond to different pressure ratios and efficiencies.

Therefore, rotational speed alone does not uniquely determine compressor outlet pressure or temperature.

Variable stator vanes and compressor bleed valves modify airflow conditions and compressor operating characteristics, particularly during off-design operation.

Nc and NRc provide information about core shaft speed. Nf and NRf provide information about fan or low-pressure shaft speed.

P30 and T30 describe HPC outlet thermodynamic conditions, but they are insufficient to locate an exact HPC operating point without additional information such as inlet pressure, corrected airflow and the appropriate compressor map.

**Compression work, shaft power and torque**

Chunk ID: 7860866b2ba4673398026ae62b51c4ccde31c9376a44286142d54536fc9b6e10

Ranks: {'vector': None, 'bm25': 11, 'rrf': 22, 'cross_encoder': 1}

Scores: {'rrf': 0.047619047619047616, 'cross_encoder': 1.7562789916992188}

Gap to top 5: 0.05046707678286626

Title: Compression work, shaft power and torque

specific_work is proportional to N²

For constant specific heat:

Tt_out - Tt_in = specific_work/cp

An increase in rotational speed can therefore increase compressor temperature rise and pressure ratio when comparable aerodynamic conditions and efficiencies are maintained.

However, the work coefficient depends on airflow, blade geometry, incidence and operating point. The quadratic speed relationship is not a universal law for arbitrary operating conditions.

For C-MAPSS, T30 - T24 provides an approximate indicator of HPC specific compression work, while Nc describes core rotational speed.

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

#### Retrieved top 5

**Rank 1 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: 1a9710a15bb1dd4334e7aca531305cebbed440d40c96ec0b1be06d61ea19267b

Ranks: {'vector': 10, 'bm25': 4, 'rrf': 1, 'cross_encoder': 10}

Scores: {'rrf': 0.12142857142857143, 'cross_encoder': -1.3018978834152222}

Title: P30 and Ps30 — HPC outlet total/static pressure

If P30 increases faster than Ps30 in relative terms, their ratio increases.

Changes in this pressure ratio may reflect changes in local flow conditions. They do not independently establish changes in mass flow rate, compressor efficiency or component health.
## Local Mach number and thermodynamic state

If P30 and Ps30 represent compatible total and static pressures at the same HPC outlet station, their ratio can be related to the local Mach number.

For a calorically perfect gas:

M = sqrt[2/(gamma - 1) × ((P30/Ps30)^((gamma - 1)/gamma) - 1)]

If T30 represents the corresponding local total temperature, the static temperature can be estimated as:

T_static = T30/[1 + (gamma - 1)/2 × M²]

The local flow velocity is:

V = M × sqrt(gamma × R × T_static)

**Rank 2 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 23, 'bm25': 3, 'rrf': 2, 'cross_encoder': 3}

Scores: {'rrf': 0.10722610722610723, 'cross_encoder': 1.0634181499481201}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

**Rank 3 — Sensor dependencies — residuals, correlation and operating context — NON-ANNOTATED**

Chunk ID: afed6ac25556756ae73ade983fe0ada8492781b60a86a8c8e4f1aaeb8c80a9b9

Ranks: {'vector': 5, 'bm25': 17, 'rrf': 3, 'cross_encoder': 8}

Scores: {'rrf': 0.1037037037037037, 'cross_encoder': -1.131744623184204}

Title: Sensor dependencies — residuals, correlation and operating context

Correlation or lag between T24 and T30, or Nc and P30, can arise from common operating conditions or control. Correlation does not establish causal direction. Compare within regimes and account for shared trends and autocorrelation.

## Physical relationships and multivariate residuals

Physical relationships between engine variables can support multivariate monitoring.

A reference model may estimate an expected sensor value from related variables and operating conditions.

The difference between the observed value and the expected value defines a residual:

residual = observed_value - expected_value

For example, an expected T30 may be estimated from T24, pressure-related variables, rotational speed and operating conditions.

**Rank 4 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: e149335a31088064309db71901677858aa46223b51f0d962779bd27a54e00056

Ranks: {'vector': 7, 'bm25': 13, 'rrf': 4, 'cross_encoder': 4}

Scores: {'rrf': 0.10230179028132992, 'cross_encoder': 0.8100001811981201}

Title: HPC–HPT interaction — high-pressure spool power balance

The rotational acceleration of the high-pressure spool depends on the difference between turbine driving torque and compressor resisting torque:

J * d(omega)/dt = torque_HPT - torque_HPC - torque_losses

An increase in Nc indicates a positive net accelerating torque over the corresponding physical time interval.

Changes in core speed influence the compressor operating point and can modify pressure ratio, airflow and temperature rise.

However, compressor pressure and temperature are not determined by rotational speed alone. They also depend on corrected airflow, inlet conditions, component health and engine control.

A correlation between Nc and P30 does not establish a unique causal direction.

## High-pressure shaft energy balance

**Rank 5 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: fd96c14c629ebb40d33fd52ef925873db93edfc6baa1f6edc92cb5d9c84272d1

Ranks: {'vector': 12, 'bm25': 9, 'rrf': 5, 'cross_encoder': 12}

Scores: {'rrf': 0.09808612440191387, 'cross_encoder': -1.747929573059082}

Title: P30 and Ps30 — HPC outlet total/static pressure

**Related sensors:** P30, Ps30, T30.

P30 and Ps30 describe different pressure quantities at the HPC outlet.

P30 includes the effect of fluid motion through the stagnation pressure definition, whereas Ps30 represents local static pressure.

Under compatible flow conditions, the ratio P30/Ps30 is related to the local Mach number.

If both pressures increase proportionally, their ratio remains constant, which is consistent with approximately constant local Mach number under constant gas properties.

If P30 increases faster than Ps30 in relative terms, their ratio increases.

### CROSS_ENCODER

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Compressor operating maps and operating conditions**

Chunk ID: 3c0e7da57789a186cae5b4e1add24be48551799b571803db46e24c9b09f2b5a2

Ranks: {'vector': None, 'bm25': 22, 'rrf': 39, 'cross_encoder': 17}

Scores: {'rrf': 0.03125, 'cross_encoder': -3.7171645164489746}

Gap to top 5: 3.500963509082794

Title: Compressor operating maps and operating conditions

At a given rotational speed, different mass flow rates can correspond to different pressure ratios and efficiencies.

Therefore, rotational speed alone does not uniquely determine compressor outlet pressure or temperature.

Variable stator vanes and compressor bleed valves modify airflow conditions and compressor operating characteristics, particularly during off-design operation.

Nc and NRc provide information about core shaft speed. Nf and NRf provide information about fan or low-pressure shaft speed.

P30 and T30 describe HPC outlet thermodynamic conditions, but they are insufficient to locate an exact HPC operating point without additional information such as inlet pressure, corrected airflow and the appropriate compressor map.

#### Retrieved top 5

**Rank 1 — Compression work, shaft power and torque — EXPECTED**

Chunk ID: 7860866b2ba4673398026ae62b51c4ccde31c9376a44286142d54536fc9b6e10

Ranks: {'vector': None, 'bm25': 11, 'rrf': 22, 'cross_encoder': 1}

Scores: {'rrf': 0.047619047619047616, 'cross_encoder': 1.7562789916992188}

Title: Compression work, shaft power and torque

specific_work is proportional to N²

For constant specific heat:

Tt_out - Tt_in = specific_work/cp

An increase in rotational speed can therefore increase compressor temperature rise and pressure ratio when comparable aerodynamic conditions and efficiencies are maintained.

However, the work coefficient depends on airflow, blade geometry, incidence and operating point. The quadratic speed relationship is not a universal law for arbitrary operating conditions.

For C-MAPSS, T30 - T24 provides an approximate indicator of HPC specific compression work, while Nc describes core rotational speed.

T24 - T2 provides an approximate indicator of the cumulative low-pressure core compression work, while Nf describes fan rotational speed.

**Rank 2 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: 8c4e66f1ac767784d96ed5e8f2b3a58558e95497041f704f549256ddc291d2b0

Ranks: {'vector': None, 'bm25': 18, 'rrf': 31, 'cross_encoder': 2}

Scores: {'rrf': 0.03571428571428571, 'cross_encoder': 1.096344232559204}

Title: HPC–HPT interaction — high-pressure spool power balance

A correlation between Nc and P30 does not establish a unique causal direction.

## High-pressure shaft energy balance

In a conventional two-spool turbofan, the high-pressure turbine supplies mechanical power to the high-pressure compressor.

Under steady-state operating conditions:

eta_m_HP × Power_HPT = Power_HPC + Power_accessories_HP

For simplified adiabatic component models:

Power_HPC = mass_flow_air × cp_air × (T30 - T24)

Power_HPT = mass_flow_gas × (ht_HPT_in - ht_HPT_out)

An increase in HPC power demand must be matched by the available HPT power during steady operation.

During transient operation, a mismatch between turbine torque and compressor resisting torque changes the rotational speed of the high-pressure shaft.

**Rank 3 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 23, 'bm25': 3, 'rrf': 2, 'cross_encoder': 3}

Scores: {'rrf': 0.10722610722610723, 'cross_encoder': 1.0634181499481201}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

**Rank 4 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: e149335a31088064309db71901677858aa46223b51f0d962779bd27a54e00056

Ranks: {'vector': 7, 'bm25': 13, 'rrf': 4, 'cross_encoder': 4}

Scores: {'rrf': 0.10230179028132992, 'cross_encoder': 0.8100001811981201}

Title: HPC–HPT interaction — high-pressure spool power balance

The rotational acceleration of the high-pressure spool depends on the difference between turbine driving torque and compressor resisting torque:

J * d(omega)/dt = torque_HPT - torque_HPC - torque_losses

An increase in Nc indicates a positive net accelerating torque over the corresponding physical time interval.

Changes in core speed influence the compressor operating point and can modify pressure ratio, airflow and temperature rise.

However, compressor pressure and temperature are not determined by rotational speed alone. They also depend on corrected airflow, inlet conditions, component health and engine control.

A correlation between Nc and P30 does not establish a unique causal direction.

## High-pressure shaft energy balance

**Rank 5 — Sensor trend — linear temporal regression and drift — NON-ANNOTATED**

Chunk ID: 8b7623e55d9013d1501ac1e887c344a9e75d4f7bf37cdb313346f3eb0a0d7794

Ranks: {'vector': 2, 'bm25': None, 'rrf': 12, 'cross_encoder': 5}

Scores: {'rrf': 0.08333333333333333, 'cross_encoder': -0.21620100736618042}

Title: Sensor trend — linear temporal regression and drift

A temporal trend describes the evolution of a variable at a given station over successive observations.

For example, T30 being higher than T24 is consistent with normal compression. However, an increasing T30 over successive engine cycles requires a separate explanation.

Changes in operating conditions, component efficiency, airflow, engine control and measurement errors can produce temporal trends.

Steady-state thermodynamic equations provide conditional interpretation mechanisms but do not independently predict the direction of long-term sensor trends.

Sensor trends should be compared under similar operating conditions whenever possible.

---

## Q078 — What could explain a positive correlation between T30 and T50?

Category: statistical_interpretation
Difficulty: complex
Candidates: 43

### RRF

Recall@5: 66.67%
Candidate recall: 100.00%

#### Expected chunks missed

**Gas turbine component matching and off-design operation**

Chunk ID: 2348fc797a2789af491a1052ff48543b7098c85b2fd0857d88c147ed65b316e3

Ranks: {'vector': None, 'bm25': 25, 'rrf': 37, 'cross_encoder': 39}

Scores: {'rrf': 0.02857142857142857, 'cross_encoder': -11.046846389770508}

Gap to top 5: 0.0880952380952381

Title: Gas turbine component matching and off-design operation

At steady state, turbine torque balances compressor torque and other resisting torques on each shaft.

During transient operation, a net torque imbalance changes shaft rotational speed.

Changing fuel flow modifies combustion energy input and can change turbine power, shaft speeds, compressor operating points, pressures and temperatures.

Changing inlet conditions can also modify the operating points of several components simultaneously.

Consequently, a variation in one engine measurement can be associated with variations in several other measurements without representing a direct causal relationship between those sensors.

Constant inlet conditions do not guarantee constant internal operating conditions.

#### Retrieved top 5

**Rank 1 — Thermodynamic relationship between HPC outlet and LPT outlet temperatures — EXPECTED**

Chunk ID: 1a64501172d3ac84b36d642647da4c5a01f0760b853808381ccfc503b6831c78

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 7.323103427886963}

Title: Thermodynamic relationship between HPC outlet and LPT outlet temperatures

A positive correlation between T30 and T50 is physically compatible with shared thermodynamic influences but does not establish a unique causal relationship.

The difference T50 - T30 must not be interpreted as the temperature rise across the combustion chamber or the temperature drop across a turbine.

**Rank 2 — Sensor dependencies — residuals, correlation and operating context — NON-ANNOTATED**

Chunk ID: afed6ac25556756ae73ade983fe0ada8492781b60a86a8c8e4f1aaeb8c80a9b9

Ranks: {'vector': 3, 'bm25': 2, 'rrf': 2, 'cross_encoder': 3}

Scores: {'rrf': 0.16025641025641024, 'cross_encoder': 2.744948625564575}

Title: Sensor dependencies — residuals, correlation and operating context

Correlation or lag between T24 and T30, or Nc and P30, can arise from common operating conditions or control. Correlation does not establish causal direction. Compare within regimes and account for shared trends and autocorrelation.

## Physical relationships and multivariate residuals

Physical relationships between engine variables can support multivariate monitoring.

A reference model may estimate an expected sensor value from related variables and operating conditions.

The difference between the observed value and the expected value defines a residual:

residual = observed_value - expected_value

For example, an expected T30 may be estimated from T24, pressure-related variables, rotational speed and operating conditions.

**Rank 3 — Thermodynamic relationship between HPC outlet and LPT outlet temperatures — EXPECTED**

Chunk ID: 0cafdc1d11306e7302ec184e49cc90d869ac2878accfd2120a335844fad0d30c

Ranks: {'vector': 5, 'bm25': 8, 'rrf': 3, 'cross_encoder': 5}

Scores: {'rrf': 0.12222222222222222, 'cross_encoder': 2.0206618309020996}

Title: Thermodynamic relationship between HPC outlet and LPT outlet temperatures

The simplified combustor energy balance gives:

ht4 = (ht30 + eta_b × f × LHV)/(1 + f)

Combining these relationships gives:

ht50 = (ht30 + eta_b × f × LHV)/(1 + f) - w_HPT - w_LPT

The relationship between T30 and T50 therefore depends on:

- Compressor outlet total enthalpy.
- Fuel-to-air ratio and combustion efficiency.
- High-pressure turbine work extraction.
- Low-pressure turbine work extraction.
- Gas thermodynamic properties.
- Cooling and bleed flows.

At fixed fuel-to-air ratio and turbine specific work, increasing compressor outlet enthalpy increases turbine outlet enthalpy in the simplified model.

However, these quantities are coupled through engine operation and control. Their simultaneous variations can alter the relationship between T30 and T50.

**Rank 4 — Low-pressure spool power balance and T24–T50 coupling — NON-ANNOTATED**

Chunk ID: 88f6a33ccef8829212e901fb9058064622dc76c8ea1e0cc507b813970c88fd3a

Ranks: {'vector': 12, 'bm25': 4, 'rrf': 4, 'cross_encoder': 2}

Scores: {'rrf': 0.11688311688311688, 'cross_encoder': 4.5020599365234375}

Title: Low-pressure spool power balance and T24–T50 coupling

However, changes in fuel flow, turbine inlet conditions, mass flow and engine control may modify this relationship.

There is no universal positive or negative relationship between T24 and T50 across operating cycles.

## Shaft dynamics

A net torque imbalance changes fan speed; speed alone cannot identify driving or resisting torque. Changes in Nf can influence P15 and airflow distribution depending on maps and control. The NASA ITB architecture is an example of equilibrium power matching, not a C-MAPSS station model. See REL-DYN-TORQUE.

**Rank 5 — Sensor dependencies — residuals, correlation and operating context — NON-ANNOTATED**

Chunk ID: 1837cf80eafe533126c8d5b6b236a7ec5b54c7fb6033a2df034406c0ea8f828c

Ranks: {'vector': 10, 'bm25': 5, 'rrf': 5, 'cross_encoder': 15}

Scores: {'rrf': 0.11666666666666667, 'cross_encoder': -0.3362492322921753}

Title: Sensor dependencies — residuals, correlation and operating context

For example, an expected T30 may be estimated from T24, pressure-related variables, rotational speed and operating conditions.

A persistent residual trend indicates that the observed relationship differs from the reference behavior.

Such a deviation may result from component degradation, changing operating conditions, sensor errors or model limitations.

Correlation and temporal precedence alone do not establish physical causality.

A lag measured in C-MAPSS cycles must not be interpreted directly as a physical propagation delay in seconds.

### CROSS_ENCODER

Recall@5: 66.67%
Candidate recall: 100.00%

#### Expected chunks missed

**Gas turbine component matching and off-design operation**

Chunk ID: 2348fc797a2789af491a1052ff48543b7098c85b2fd0857d88c147ed65b316e3

Ranks: {'vector': None, 'bm25': 25, 'rrf': 37, 'cross_encoder': 39}

Scores: {'rrf': 0.02857142857142857, 'cross_encoder': -11.046846389770508}

Gap to top 5: 13.067508220672607

Title: Gas turbine component matching and off-design operation

At steady state, turbine torque balances compressor torque and other resisting torques on each shaft.

During transient operation, a net torque imbalance changes shaft rotational speed.

Changing fuel flow modifies combustion energy input and can change turbine power, shaft speeds, compressor operating points, pressures and temperatures.

Changing inlet conditions can also modify the operating points of several components simultaneously.

Consequently, a variation in one engine measurement can be associated with variations in several other measurements without representing a direct causal relationship between those sensors.

Constant inlet conditions do not guarantee constant internal operating conditions.

#### Retrieved top 5

**Rank 1 — Thermodynamic relationship between HPC outlet and LPT outlet temperatures — EXPECTED**

Chunk ID: 1a64501172d3ac84b36d642647da4c5a01f0760b853808381ccfc503b6831c78

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 7.323103427886963}

Title: Thermodynamic relationship between HPC outlet and LPT outlet temperatures

A positive correlation between T30 and T50 is physically compatible with shared thermodynamic influences but does not establish a unique causal relationship.

The difference T50 - T30 must not be interpreted as the temperature rise across the combustion chamber or the temperature drop across a turbine.

**Rank 2 — Low-pressure spool power balance and T24–T50 coupling — NON-ANNOTATED**

Chunk ID: 88f6a33ccef8829212e901fb9058064622dc76c8ea1e0cc507b813970c88fd3a

Ranks: {'vector': 12, 'bm25': 4, 'rrf': 4, 'cross_encoder': 2}

Scores: {'rrf': 0.11688311688311688, 'cross_encoder': 4.5020599365234375}

Title: Low-pressure spool power balance and T24–T50 coupling

However, changes in fuel flow, turbine inlet conditions, mass flow and engine control may modify this relationship.

There is no universal positive or negative relationship between T24 and T50 across operating cycles.

## Shaft dynamics

A net torque imbalance changes fan speed; speed alone cannot identify driving or resisting torque. Changes in Nf can influence P15 and airflow distribution depending on maps and control. The NASA ITB architecture is an example of equilibrium power matching, not a C-MAPSS station model. See REL-DYN-TORQUE.

**Rank 3 — Sensor dependencies — residuals, correlation and operating context — NON-ANNOTATED**

Chunk ID: afed6ac25556756ae73ade983fe0ada8492781b60a86a8c8e4f1aaeb8c80a9b9

Ranks: {'vector': 3, 'bm25': 2, 'rrf': 2, 'cross_encoder': 3}

Scores: {'rrf': 0.16025641025641024, 'cross_encoder': 2.744948625564575}

Title: Sensor dependencies — residuals, correlation and operating context

Correlation or lag between T24 and T30, or Nc and P30, can arise from common operating conditions or control. Correlation does not establish causal direction. Compare within regimes and account for shared trends and autocorrelation.

## Physical relationships and multivariate residuals

Physical relationships between engine variables can support multivariate monitoring.

A reference model may estimate an expected sensor value from related variables and operating conditions.

The difference between the observed value and the expected value defines a residual:

residual = observed_value - expected_value

For example, an expected T30 may be estimated from T24, pressure-related variables, rotational speed and operating conditions.

**Rank 4 — Thermodynamic relationship between HPC outlet and LPT outlet temperatures — NON-ANNOTATED**

Chunk ID: 1bc037985254e971c0174b381dcd7f13ca36461a57d05cc2c4a1fe7032bc60d6

Ranks: {'vector': 9, 'bm25': 10, 'rrf': 7, 'cross_encoder': 4}

Scores: {'rrf': 0.10263157894736842, 'cross_encoder': 2.400331497192383}

Title: Thermodynamic relationship between HPC outlet and LPT outlet temperatures

# Thermodynamic relationship between HPC outlet and LPT outlet temperatures

T30 measures the total temperature at the high-pressure compressor outlet. T50 measures the total temperature at the low-pressure turbine outlet.

Between these stations, the working fluid passes through the combustion chamber, high-pressure turbine and low-pressure turbine.

The combustion chamber increases total enthalpy through fuel energy addition. The turbines subsequently decrease total enthalpy by extracting mechanical work.

For a simplified core flow without cooling injection or additional bleed:

ht50 = ht4 - w_HPT - w_LPT

where ht4 is the combustor outlet total enthalpy.

The simplified combustor energy balance gives:

ht4 = (ht30 + eta_b × f × LHV)/(1 + f)

Combining these relationships gives:

**Rank 5 — Thermodynamic relationship between HPC outlet and LPT outlet temperatures — EXPECTED**

Chunk ID: 0cafdc1d11306e7302ec184e49cc90d869ac2878accfd2120a335844fad0d30c

Ranks: {'vector': 5, 'bm25': 8, 'rrf': 3, 'cross_encoder': 5}

Scores: {'rrf': 0.12222222222222222, 'cross_encoder': 2.0206618309020996}

Title: Thermodynamic relationship between HPC outlet and LPT outlet temperatures

The simplified combustor energy balance gives:

ht4 = (ht30 + eta_b × f × LHV)/(1 + f)

Combining these relationships gives:

ht50 = (ht30 + eta_b × f × LHV)/(1 + f) - w_HPT - w_LPT

The relationship between T30 and T50 therefore depends on:

- Compressor outlet total enthalpy.
- Fuel-to-air ratio and combustion efficiency.
- High-pressure turbine work extraction.
- Low-pressure turbine work extraction.
- Gas thermodynamic properties.
- Cooling and bleed flows.

At fixed fuel-to-air ratio and turbine specific work, increasing compressor outlet enthalpy increases turbine outlet enthalpy in the simplified model.

However, these quantities are coupled through engine operation and control. Their simultaneous variations can alter the relationship between T30 and T50.

---

## Q079 — Why might W32 and T50 vary together?

Category: statistical_interpretation
Difficulty: complex
Candidates: 44

### RRF

Recall@5: 33.33%
Candidate recall: 100.00%

#### Expected chunks missed

**Gas turbine component matching and off-design operation**

Chunk ID: 2348fc797a2789af491a1052ff48543b7098c85b2fd0857d88c147ed65b316e3

Ranks: {'vector': 21, 'bm25': None, 'rrf': 35, 'cross_encoder': 41}

Scores: {'rrf': 0.03225806451612903, 'cross_encoder': -9.669411659240723}

Gap to top 5: 0.09472606246799795

Title: Gas turbine component matching and off-design operation

At steady state, turbine torque balances compressor torque and other resisting torques on each shaft.

During transient operation, a net torque imbalance changes shaft rotational speed.

Changing fuel flow modifies combustion energy input and can change turbine power, shaft speeds, compressor operating points, pressures and temperatures.

Changing inlet conditions can also modify the operating points of several components simultaneously.

Consequently, a variation in one engine measurement can be associated with variations in several other measurements without representing a direct causal relationship between those sensors.

Constant inlet conditions do not guarantee constant internal operating conditions.

**Turbine cooling, bleed extraction and mixing**

Chunk ID: 81e5e16e2a8c7617b6e91f0de90f8515f583197fbf5b16be7a5d24aaa0750d8f

Ranks: {'vector': None, 'bm25': 16, 'rrf': 31, 'cross_encoder': 20}

Scores: {'rrf': 0.038461538461538464, 'cross_encoder': -2.2719569206237793}

Gap to top 5: 0.08852258852258851

Title: Turbine cooling, bleed extraction and mixing

For simplified adiabatic mixing of hot gas and cooling air without shaft work:

mass_flow_mix = mass_flow_hot + mass_flow_cool

ht_mix = (mass_flow_hot × ht_hot + mass_flow_cool × ht_cool)/(mass_flow_hot + mass_flow_cool)

At fixed hot gas conditions and cooling air enthalpy, increasing the cooling mass flow decreases the mixed total enthalpy if the cooling air enthalpy is lower than the hot gas enthalpy.

However, turbine cooling also affects aerodynamic losses, turbine work extraction, component matching and metal temperatures.

W31 and W32 represent cooling bleed mass flows associated with the high-pressure and low-pressure turbines.

htBleed represents a bleed enthalpy quantity whose exact measurement convention must be verified.

#### Retrieved top 5

**Rank 1 — Turbine cooling, bleed extraction and mixing — EXPECTED**

Chunk ID: 9af2cb9117cd2d17abd964fec470d07ce8425fdab1ff1c389c30893d6f5d546b

Ranks: {'vector': 5, 'bm25': 3, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.14358974358974358, 'cross_encoder': 4.977839469909668}

Title: Turbine cooling, bleed extraction and mixing

htBleed represents a bleed enthalpy quantity whose exact measurement convention must be verified.

An increase in W31 or W32 does not necessarily produce a decrease in T50 because combustion conditions, turbine work and gas mass flow may also change.

Cooling effectiveness depends on coolant temperature, pressure, flow, geometry and hot gas conditions. Gas mixing temperature is distinct from blade metal temperature.

**Rank 2 — Low-pressure turbine (LPT) — turbine basse pression — NON-ANNOTATED**

Chunk ID: 858ce0a5eeefd68e9b342e28beecf9e3f66993e6cbf675be766dc1994746fd6b

Ranks: {'vector': 9, 'bm25': 1, 'rrf': 2, 'cross_encoder': 2}

Scores: {'rrf': 0.14354066985645933, 'cross_encoder': 4.377932548522949}

Title: Low-pressure turbine (LPT) — turbine basse pression

# Low-pressure turbine (LPT) — turbine basse pression

The LPT supplies mechanical work to the fan and LPC in the conventional two-spool model. T50 is total temperature at LPT outlet; W32 is LPT coolant bleed. T50 is downstream of combustion and turbine expansion, so its trend depends on upstream gas temperature, expansion, flow, cooling and operating point. It does not isolate LPT efficiency. See REL-LP and EQ-TURB.

**Rank 3 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: 8b482a587691485c2aab1e9967ff7c7b8fd5e8a011dbe89dee6f17d02205a043

Ranks: {'vector': 7, 'bm25': 2, 'rrf': 3, 'cross_encoder': 8}

Scores: {'rrf': 0.14215686274509803, 'cross_encoder': 2.27508807182312}

Title: Turbine performance maps and HPT–LPT coupling

A turbine map must not be reconstructed from T50 and rotational speed alone.

## HPT–LPT coupling

**Related sensors:** T50, Nc, Nf, W31, W32, farB.

The high-pressure turbine extracts energy from the combustion gases to drive the high-pressure compressor.

The gas leaving the HPT subsequently enters the LPT in a conventional two-spool turbofan without interstage combustion.

The thermodynamic outlet conditions of the HPT therefore influence the inlet conditions of the LPT.

The LPT extracts additional energy to drive the fan and low-pressure compressor.

T50 represents the total temperature after these successive expansion processes.

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

**Rank 4 — Thermodynamic relationship between HPC outlet and LPT outlet temperatures — NON-ANNOTATED**

Chunk ID: 1a64501172d3ac84b36d642647da4c5a01f0760b853808381ccfc503b6831c78

Ranks: {'vector': 1, 'bm25': 10, 'rrf': 4, 'cross_encoder': 10}

Scores: {'rrf': 0.14090909090909093, 'cross_encoder': 0.8496754765510559}

Title: Thermodynamic relationship between HPC outlet and LPT outlet temperatures

A positive correlation between T30 and T50 is physically compatible with shared thermodynamic influences but does not establish a unique causal relationship.

The difference T50 - T30 must not be interpreted as the temperature rise across the combustion chamber or the temperature drop across a turbine.

**Rank 5 — Turbine expansion, work and efficiency — NON-ANNOTATED**

Chunk ID: 1c1ab878e20bf0ca3db30c62b36b690e918a6349be7b2260ad61d2b63635f974

Ranks: {'vector': 8, 'bm25': 4, 'rrf': 5, 'cross_encoder': 6}

Scores: {'rrf': 0.12698412698412698, 'cross_encoder': 2.7651150226593018}

Title: Turbine expansion, work and efficiency

The actual outlet total temperature is therefore:

Tt_out = Tt_in × [1 - eta_t × (1 - (Pt_out/Pt_in)^((gamma - 1)/gamma))]

At fixed turbine inlet temperature and pressure ratio, decreasing turbine efficiency reduces the extracted specific work and increases the outlet total temperature.

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

T50 measures the LPT outlet total temperature.

T50 alone cannot determine turbine work or turbine efficiency because the corresponding turbine inlet temperature and pressure ratio are required.

Cooling flows such as W31 and W32 introduce additional mass and enthalpy terms, limiting the direct applicability of the uncooled turbine model.

## Polytropic efficiency

### CROSS_ENCODER

Recall@5: 33.33%
Candidate recall: 100.00%

#### Expected chunks missed

**Gas turbine component matching and off-design operation**

Chunk ID: 2348fc797a2789af491a1052ff48543b7098c85b2fd0857d88c147ed65b316e3

Ranks: {'vector': 21, 'bm25': None, 'rrf': 35, 'cross_encoder': 41}

Scores: {'rrf': 0.03225806451612903, 'cross_encoder': -9.669411659240723}

Gap to top 5: 12.554978609085083

Title: Gas turbine component matching and off-design operation

At steady state, turbine torque balances compressor torque and other resisting torques on each shaft.

During transient operation, a net torque imbalance changes shaft rotational speed.

Changing fuel flow modifies combustion energy input and can change turbine power, shaft speeds, compressor operating points, pressures and temperatures.

Changing inlet conditions can also modify the operating points of several components simultaneously.

Consequently, a variation in one engine measurement can be associated with variations in several other measurements without representing a direct causal relationship between those sensors.

Constant inlet conditions do not guarantee constant internal operating conditions.

**Turbine cooling, bleed extraction and mixing**

Chunk ID: 81e5e16e2a8c7617b6e91f0de90f8515f583197fbf5b16be7a5d24aaa0750d8f

Ranks: {'vector': None, 'bm25': 16, 'rrf': 31, 'cross_encoder': 20}

Scores: {'rrf': 0.038461538461538464, 'cross_encoder': -2.2719569206237793}

Gap to top 5: 5.15752387046814

Title: Turbine cooling, bleed extraction and mixing

For simplified adiabatic mixing of hot gas and cooling air without shaft work:

mass_flow_mix = mass_flow_hot + mass_flow_cool

ht_mix = (mass_flow_hot × ht_hot + mass_flow_cool × ht_cool)/(mass_flow_hot + mass_flow_cool)

At fixed hot gas conditions and cooling air enthalpy, increasing the cooling mass flow decreases the mixed total enthalpy if the cooling air enthalpy is lower than the hot gas enthalpy.

However, turbine cooling also affects aerodynamic losses, turbine work extraction, component matching and metal temperatures.

W31 and W32 represent cooling bleed mass flows associated with the high-pressure and low-pressure turbines.

htBleed represents a bleed enthalpy quantity whose exact measurement convention must be verified.

#### Retrieved top 5

**Rank 1 — Turbine cooling, bleed extraction and mixing — EXPECTED**

Chunk ID: 9af2cb9117cd2d17abd964fec470d07ce8425fdab1ff1c389c30893d6f5d546b

Ranks: {'vector': 5, 'bm25': 3, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.14358974358974358, 'cross_encoder': 4.977839469909668}

Title: Turbine cooling, bleed extraction and mixing

htBleed represents a bleed enthalpy quantity whose exact measurement convention must be verified.

An increase in W31 or W32 does not necessarily produce a decrease in T50 because combustion conditions, turbine work and gas mass flow may also change.

Cooling effectiveness depends on coolant temperature, pressure, flow, geometry and hot gas conditions. Gas mixing temperature is distinct from blade metal temperature.

**Rank 2 — Low-pressure turbine (LPT) — turbine basse pression — NON-ANNOTATED**

Chunk ID: 858ce0a5eeefd68e9b342e28beecf9e3f66993e6cbf675be766dc1994746fd6b

Ranks: {'vector': 9, 'bm25': 1, 'rrf': 2, 'cross_encoder': 2}

Scores: {'rrf': 0.14354066985645933, 'cross_encoder': 4.377932548522949}

Title: Low-pressure turbine (LPT) — turbine basse pression

# Low-pressure turbine (LPT) — turbine basse pression

The LPT supplies mechanical work to the fan and LPC in the conventional two-spool model. T50 is total temperature at LPT outlet; W32 is LPT coolant bleed. T50 is downstream of combustion and turbine expansion, so its trend depends on upstream gas temperature, expansion, flow, cooling and operating point. It does not isolate LPT efficiency. See REL-LP and EQ-TURB.

**Rank 3 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: a36218933a0d53b7ee2d36976c2c2be18d4874cf0c9f17a363629a3bf058f2e5

Ranks: {'vector': 2, 'bm25': 13, 'rrf': 6, 'cross_encoder': 3}

Scores: {'rrf': 0.12681159420289856, 'cross_encoder': 4.1959710121154785}

Title: Turbine performance maps and HPT–LPT coupling

Changes in combustion energy, HPT work extraction, LPT work extraction or cooling airflow can influence T50.

A variation in T50 cannot be uniquely attributed to one turbine because intermediate turbine temperatures and pressures are not directly available in the standard dataset.

For a simplified uncooled flow without interstage combustion, ht50 = ht_HPT_in - w_HPT - w_LPT. See EQ-TURB for expansion equations.

**Rank 4 — Low-pressure spool power balance and T24–T50 coupling — NON-ANNOTATED**

Chunk ID: 88f6a33ccef8829212e901fb9058064622dc76c8ea1e0cc507b813970c88fd3a

Ranks: {'vector': 4, 'bm25': 19, 'rrf': 8, 'cross_encoder': 4}

Scores: {'rrf': 0.10591133004926108, 'cross_encoder': 3.7465686798095703}

Title: Low-pressure spool power balance and T24–T50 coupling

However, changes in fuel flow, turbine inlet conditions, mass flow and engine control may modify this relationship.

There is no universal positive or negative relationship between T24 and T50 across operating cycles.

## Shaft dynamics

A net torque imbalance changes fan speed; speed alone cannot identify driving or resisting torque. Changes in Nf can influence P15 and airflow distribution depending on maps and control. The NASA ITB architecture is an example of equilibrium power matching, not a C-MAPSS station model. See REL-DYN-TORQUE.

**Rank 5 — Thermodynamic cycle of a turbofan engine — NON-ANNOTATED**

Chunk ID: e280785f22b2f03fe34dcf947557b9ad07b83eb5fa67fbcce6b6a85e404603ef

Ranks: {'vector': 3, 'bm25': 20, 'rrf': 7, 'cross_encoder': 5}

Scores: {'rrf': 0.11025641025641025, 'cross_encoder': 2.8855669498443604}

Title: Thermodynamic cycle of a turbofan engine

However, no universal ordering between T30 and T50 can be established because combustion adds energy between these measurement stations, while the turbines subsequently extract energy.

Spatial temperature differences between engine stations must not be confused with temporal temperature variations across operating cycles.

---

## Q081 — Can a rising T30 minus T24 trend establish declining HPC efficiency?

Category: statistical_interpretation
Difficulty: complex
Candidates: 41

### RRF

Recall@5: 33.33%
Candidate recall: 66.67%

#### Expected chunks missed

**Compression work, shaft power and torque**

Chunk ID: 143eb64e378424f85d45f0c6e9b5557ffef545b95fa7090a0a560caf7ba8256e

Ranks: {'vector': None, 'bm25': 24, 'rrf': 32, 'cross_encoder': 33}

Scores: {'rrf': 0.029411764705882353, 'cross_encoder': -5.891995906829834}

Gap to top 5: 0.09937611408199643

Title: Compression work, shaft power and torque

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

#### Retrieved top 5

**Rank 1 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: 002d9dfe5a9462018b604dd6f9f2041624ea2a33705ff968966a6cabd8067ccb

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 6.91847038269043}

Title: Compressor pressure, temperature and isentropic efficiency

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

**Rank 2 — Sensor trend — linear temporal regression and drift — NON-ANNOTATED**

Chunk ID: 8b7623e55d9013d1501ac1e887c344a9e75d4f7bf37cdb313346f3eb0a0d7794

Ranks: {'vector': 4, 'bm25': 3, 'rrf': 2, 'cross_encoder': 6}

Scores: {'rrf': 0.14835164835164835, 'cross_encoder': 1.4305795431137085}

Title: Sensor trend — linear temporal regression and drift

A temporal trend describes the evolution of a variable at a given station over successive observations.

For example, T30 being higher than T24 is consistent with normal compression. However, an increasing T30 over successive engine cycles requires a separate explanation.

Changes in operating conditions, component efficiency, airflow, engine control and measurement errors can produce temporal trends.

Steady-state thermodynamic equations provide conditional interpretation mechanisms but do not independently predict the direction of long-term sensor trends.

Sensor trends should be compared under similar operating conditions whenever possible.

**Rank 3 — High-pressure compressor (HPC) — compresseur haute pression — NON-ANNOTATED**

Chunk ID: 91371c0eb5060059b17908b39d233a102ceb42d5f81a0c3f48fc4d21a498d7b3

Ranks: {'vector': 8, 'bm25': 2, 'rrf': 3, 'cross_encoder': 3}

Scores: {'rrf': 0.1388888888888889, 'cross_encoder': 2.423783302307129}

Title: High-pressure compressor (HPC) — compresseur haute pression

# High-pressure compressor (HPC) — compresseur haute pression

The HPC increases core-flow total pressure before combustion by receiving mechanical work from the high-pressure spool. The associated C-MAPSS outlet variables are T30 (total temperature), P30 (total pressure), Ps30 (static pressure). T24 describes LPC outlet total temperature; Nc and NRc describe core speed and corrected core speed, respectively.

Relevant physical principles: steady-flow energy balance, compressible flow, isentropic and polytropic compression, shaft power balance. See EQ-COMP, EQ-TOTAL, EQ-COMP, REL-P30-PS30, REL-HP. A rising T30 at unchanged T24 is not a unique signature of HPC degradation. Inlet total pressure, mass flow, operating point and efficiency must be considered.

**Rank 4 — Compressor pressure, temperature and isentropic efficiency — EXPECTED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 5, 'bm25': 5, 'rrf': 4, 'cross_encoder': 2}

Scores: {'rrf': 0.13333333333333333, 'cross_encoder': 3.6737020015716553}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

**Rank 5 — T30 — Total temperature at HPC outlet — NON-ANNOTATED**

Chunk ID: 24b4d0c161b7a86bfdb6362f72b8d8c4220eb55661d00d6de5aa7810afccbd7d

Ranks: {'vector': 2, 'bm25': 12, 'rrf': 5, 'cross_encoder': 7}

Scores: {'rrf': 0.12878787878787878, 'cross_encoder': 1.0164012908935547}

Title: T30 — Total temperature at HPC outlet

# T30 — Total temperature at HPC outlet

Original table terminology: Total temperature at HPC outlet. Unit: °R. Associated knowledge: HPC. Interpretation: compression temperature rise; EQ-COMP.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

### CROSS_ENCODER

Recall@5: 33.33%
Candidate recall: 66.67%

#### Expected chunks missed

**Compression work, shaft power and torque**

Chunk ID: 143eb64e378424f85d45f0c6e9b5557ffef545b95fa7090a0a560caf7ba8256e

Ranks: {'vector': None, 'bm25': 24, 'rrf': 32, 'cross_encoder': 33}

Scores: {'rrf': 0.029411764705882353, 'cross_encoder': -5.891995906829834}

Gap to top 5: 7.961863994598389

Title: Compression work, shaft power and torque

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

#### Retrieved top 5

**Rank 1 — Compressor pressure, temperature and isentropic efficiency — NON-ANNOTATED**

Chunk ID: 002d9dfe5a9462018b604dd6f9f2041624ea2a33705ff968966a6cabd8067ccb

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 6.91847038269043}

Title: Compressor pressure, temperature and isentropic efficiency

## LPC–HPC thermal coupling

T24 approximates HPC inlet total temperature if intermediate duct effects are negligible. Rising T30 at stable T24 indicates increased temperature rise, not uniquely efficiency loss. Rising T30 with falling P30 requires examination of inlet pressure, airflow, speed and efficiency. Rising T30 and P30 may reflect an operating point change. No temporal delay follows from the cycle equation. See EQ-COMP-WORK for specific work and power.

**Rank 2 — Compressor pressure, temperature and isentropic efficiency — EXPECTED**

Chunk ID: e1babca3d1730ba9e913a2e77a4f0511b54fcd69e5d36f6974b3b21a83d71eeb

Ranks: {'vector': 5, 'bm25': 5, 'rrf': 4, 'cross_encoder': 2}

Scores: {'rrf': 0.13333333333333333, 'cross_encoder': 3.6737020015716553}

Title: Compressor pressure, temperature and isentropic efficiency

At constant inlet temperature and pressure ratio, decreasing compressor efficiency increases its actual outlet total temperature.

At constant pressure ratio and efficiency, increasing inlet total temperature increases outlet total temperature.

For the HPC, T24 and T30 provide approximate inlet and outlet total temperatures, while P30 provides the outlet total pressure.

The exact HPC inlet total pressure is not directly available in the standard C-MAPSS sensor set.

P2 and P15 must not be substituted for the HPC inlet pressure without a justified physical model.

An observed increase in T30 may therefore be contextualized using inlet temperature, pressure ratio and efficiency relationships, but cannot uniquely identify which parameter has changed.

## LPC–HPC thermal coupling

**Rank 3 — High-pressure compressor (HPC) — compresseur haute pression — NON-ANNOTATED**

Chunk ID: 91371c0eb5060059b17908b39d233a102ceb42d5f81a0c3f48fc4d21a498d7b3

Ranks: {'vector': 8, 'bm25': 2, 'rrf': 3, 'cross_encoder': 3}

Scores: {'rrf': 0.1388888888888889, 'cross_encoder': 2.423783302307129}

Title: High-pressure compressor (HPC) — compresseur haute pression

# High-pressure compressor (HPC) — compresseur haute pression

The HPC increases core-flow total pressure before combustion by receiving mechanical work from the high-pressure spool. The associated C-MAPSS outlet variables are T30 (total temperature), P30 (total pressure), Ps30 (static pressure). T24 describes LPC outlet total temperature; Nc and NRc describe core speed and corrected core speed, respectively.

Relevant physical principles: steady-flow energy balance, compressible flow, isentropic and polytropic compression, shaft power balance. See EQ-COMP, EQ-TOTAL, EQ-COMP, REL-P30-PS30, REL-HP. A rising T30 at unchanged T24 is not a unique signature of HPC degradation. Inlet total pressure, mass flow, operating point and efficiency must be considered.

**Rank 4 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: 1a9710a15bb1dd4334e7aca531305cebbed440d40c96ec0b1be06d61ea19267b

Ranks: {'vector': 6, 'bm25': 11, 'rrf': 8, 'cross_encoder': 4}

Scores: {'rrf': 0.11011904761904762, 'cross_encoder': 2.1755924224853516}

Title: P30 and Ps30 — HPC outlet total/static pressure

If P30 increases faster than Ps30 in relative terms, their ratio increases.

Changes in this pressure ratio may reflect changes in local flow conditions. They do not independently establish changes in mass flow rate, compressor efficiency or component health.
## Local Mach number and thermodynamic state

If P30 and Ps30 represent compatible total and static pressures at the same HPC outlet station, their ratio can be related to the local Mach number.

For a calorically perfect gas:

M = sqrt[2/(gamma - 1) × ((P30/Ps30)^((gamma - 1)/gamma) - 1)]

If T30 represents the corresponding local total temperature, the static temperature can be estimated as:

T_static = T30/[1 + (gamma - 1)/2 × M²]

The local flow velocity is:

V = M × sqrt(gamma × R × T_static)

**Rank 5 — Compressor operating maps and operating conditions — NON-ANNOTATED**

Chunk ID: 8773f5aba19cbfd438d4accea8fc43c913f4b5d5496582681650d4ce601343d5

Ranks: {'vector': 13, 'bm25': 15, 'rrf': 10, 'cross_encoder': 5}

Scores: {'rrf': 0.08347826086956522, 'cross_encoder': 2.0698680877685547}

Title: Compressor operating maps and operating conditions

Therefore, constant corrected speed does not imply constant pressure ratio, temperature rise, efficiency or specific work.

Similarly, an increase in corrected speed does not establish a unique increase in outlet pressure without information about the corresponding operating point.

For the HPC, interpreting relationships between NRc, P30 and T30 requires knowledge of inlet conditions, corrected airflow and compressor performance characteristics.

---

## Q089 — What is compressor choking in the context of a performance map?

Category: operating_conditions
Difficulty: simple
Candidates: 44

### RRF

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Total and static pressure and temperature — grandeurs totales et statiques**

Chunk ID: 88f20423a94f167c590531ab7aaf0152d2a3a69222a558f8d7fb8311a40681ea

Ranks: {'vector': 8, 'bm25': 27, 'rrf': 9, 'cross_encoder': 3}

Scores: {'rrf': 0.08258258258258258, 'cross_encoder': 1.2494274377822876}

Gap to top 5: 0.03781875521005956

Title: Total and static pressure and temperature — grandeurs totales et statiques

For a fixed flow area and gas properties, this parameter depends on Mach number.

The mass flow parameter reaches its maximum at Mach 1.

When a limiting flow section becomes choked, further reduction in downstream pressure does not necessarily increase mass flow if upstream total conditions remain fixed.

This relationship explains why compressor and turbine performance maps may contain regions where corrected mass flow changes only slightly despite variations in pressure ratio.

Absolute mass flow cannot be calculated from total pressure and total temperature alone without the corresponding flow area and Mach number or equivalent information.

#### Retrieved top 5

**Rank 1 — Compressor operating maps and operating conditions — EXPECTED**

Chunk ID: ec66d6b08c987b77d70e63a97867f1ac9f5f208efd578e9249dbae3155c1a906

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 3.6654043197631836}

Title: Compressor operating maps and operating conditions

# Compressor operating maps and operating conditions

Compressor performance depends on rotational speed, airflow, pressure ratio, inlet thermodynamic conditions and component geometry.

A compressor map represents the relationships between compressor pressure ratio, mass flow rate, rotational speed and efficiency.

Compressor maps commonly contain:

- Constant-speed lines.
- Efficiency contours.
- A surge boundary.
- A high-flow or choking region.
- An operating line.

The operating point results from the matching of the compressor with the other engine components and the control system.

At a given rotational speed, different mass flow rates can correspond to different pressure ratios and efficiencies.

**Rank 2 — Compressor operating maps and operating conditions — NON-ANNOTATED**

Chunk ID: f6c634467b79b1f166629e7bc0ceb16c06cb12a4c0cba0a8af4252cad6285130

Ranks: {'vector': 2, 'bm25': 6, 'rrf': 2, 'cross_encoder': 2}

Scores: {'rrf': 0.14583333333333331, 'cross_encoder': 2.5608158111572266}

Title: Compressor operating maps and operating conditions

The relationship between flow coefficient and work coefficient depends on blade geometry, flow incidence, compressibility and aerodynamic losses.

At low to moderate subsonic flow conditions, the relationship may be approximately linear over a limited operating range.

Near surge or choke, aerodynamic losses and flow limitations modify these relationships.

In some compressor configurations, choking can cause corrected mass flow or specific work to remain approximately constant over a range of pressure ratios.

Therefore, constant corrected speed does not imply constant pressure ratio, temperature rise, efficiency or specific work.

**Rank 3 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: 1da7dfec65e831bad22d8b97b3c2f8a31e8db66ef7d0f0c5888f282280486c93

Ranks: {'vector': 3, 'bm25': 5, 'rrf': 3, 'cross_encoder': 4}

Scores: {'rrf': 0.14358974358974358, 'cross_encoder': 0.5485949516296387}

Title: Turbine performance maps and HPT–LPT coupling

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

When turbine flow becomes choked, corrected mass flow may become relatively insensitive to further increases in expansion ratio. This does not imply constant physical mass flow under changing inlet conditions.

The turbine operating point is coupled to compressor power demand, combustion conditions and shaft speed.

Nf and Nc provide information about the rotational speeds of the low-pressure and high-pressure spools.

T50 describes the outlet total temperature of the low-pressure turbine.

The available C-MAPSS measurements do not provide all turbine inlet conditions, expansion ratios or gas mass flows required to identify the exact turbine map operating point.

**Rank 4 — Compressor operating maps and operating conditions — NON-ANNOTATED**

Chunk ID: 8773f5aba19cbfd438d4accea8fc43c913f4b5d5496582681650d4ce601343d5

Ranks: {'vector': 4, 'bm25': 8, 'rrf': 4, 'cross_encoder': 5}

Scores: {'rrf': 0.12698412698412698, 'cross_encoder': -2.7765750885009766}

Title: Compressor operating maps and operating conditions

Therefore, constant corrected speed does not imply constant pressure ratio, temperature rise, efficiency or specific work.

Similarly, an increase in corrected speed does not establish a unique increase in outlet pressure without information about the corresponding operating point.

For the HPC, interpreting relationships between NRc, P30 and T30 requires knowledge of inlet conditions, corrected airflow and compressor performance characteristics.

**Rank 5 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: 767169840d93751f7200b6a627f9d3d651f5a7756f13392ea86aa8e91510a34a

Ranks: {'vector': 13, 'bm25': 3, 'rrf': 5, 'cross_encoder': 10}

Scores: {'rrf': 0.12040133779264214, 'cross_encoder': -5.809728622436523}

Title: Turbine performance maps and HPT–LPT coupling

# Turbine performance maps and HPT–LPT coupling

Turbine performance depends on inlet thermodynamic conditions, rotational speed, gas mass flow, expansion ratio and efficiency.

A turbine performance map commonly relates corrected rotational speed and expansion pressure ratio to corrected mass flow and turbine efficiency.

For a simplified uncooled turbine:

specific_work = ht_in - ht_out

Power_turbine = mass_flow_gas × specific_work

The expansion pressure ratio and turbine efficiency determine the enthalpy drop for a given inlet thermodynamic state.

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

---

## Q093 — Why does a shaft not immediately reach its demanded speed?

Category: operating_conditions
Difficulty: intermediate
Candidates: 41

### RRF

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Desired fan speed, measured fan speed and fuel flow**

Chunk ID: 857db4719e43031e37d778be01d78e812a3405b21b4495a221f92d5cd1a3fdfd

Ranks: {'vector': 15, 'bm25': 3, 'rrf': 7, 'cross_encoder': 1}

Scores: {'rrf': 0.11692307692307694, 'cross_encoder': -0.06839533150196075}

Gap to top 5: 0.0008930150309460483

Title: Desired fan speed, measured fan speed and fuel flow

Nf_dmd represents a fan rotational speed demand, whereas Nf represents actual fan rotational speed.

When both quantities use compatible units and definitions, the tracking error can be expressed as:

speed_error = Nf_dmd - Nf

A positive error indicates that actual fan speed is below the demanded value.

A temporary tracking error may occur during acceleration because shaft inertia prevents an instantaneous response.

Persistent tracking errors may be associated with control limitations, actuator behavior, component performance or measurement errors.

PCNfR_dmd represents a corrected fan speed demand. Its exact scaling and correction convention must be established before comparing it directly with NRf.

A tracking error alone is not sufficient to diagnose a control system fault.

#### Retrieved top 5

**Rank 1 — Fuel flow, turbine torque and spool speed — réponse transitoire — EXPECTED**

Chunk ID: d18b95da18f600567b9a826d29f1194da912e3463bd47262a1aef6b2a540bd60

Ranks: {'vector': 1, 'bm25': 5, 'rrf': 1, 'cross_encoder': 3}

Scores: {'rrf': 0.1575757575757576, 'cross_encoder': -4.852543830871582}

Title: Fuel flow, turbine torque and spool speed — réponse transitoire

# Fuel flow, turbine torque and spool speed — réponse transitoire

In the two-shaft gas turbine mechanism described by Kratz, a fuel-flow change alters turbine gas-path energy and extracted power. During acceleration or deceleration, compressor and turbine torques temporarily differ, changing shaft speed. Shaft inertia prevents an instantaneous speed response. This mechanism concerns power transients, not a quantified delay between C-MAPSS cycle samples.


Source: S16 — p.1, Introduction — https://ntrs.nasa.gov/api/citations/20220016302/downloads/TransientOptimization_7.pdf#page=1


## Shaft rotational dynamics and mechanical equilibrium

The rotational dynamics of an engine shaft follow the angular momentum balance:

J × d(omega)/dt = torque_turbine - torque_compressor - torque_other

**Rank 2 — Fuel flow, turbine torque and spool speed — réponse transitoire — NON-ANNOTATED**

Chunk ID: f5e8d972f8c703b409dda76b4921a4068d216799968087dc4dbd309363ecf202

Ranks: {'vector': 3, 'bm25': 6, 'rrf': 2, 'cross_encoder': 5}

Scores: {'rrf': 0.13942307692307693, 'cross_encoder': -6.121127128601074}

Title: Fuel flow, turbine torque and spool speed — réponse transitoire

Constant rotational speed does not imply zero mechanical power. Turbine and compressor powers can be large while their torques remain balanced.

The high-pressure and low-pressure shafts have separate mechanical balances but remain coupled through the engine gas path.

Nf and Nc describe the corresponding physical rotational speeds.

Successive C-MAPSS operating cycles must not automatically be interpreted as equally spaced physical time measurements in seconds.

A speed variation between operating cycles does not directly provide instantaneous shaft acceleration or net torque without appropriate timing information.

**Rank 3 — Nf_dmd — Demanded fan speed — NON-ANNOTATED**

Chunk ID: a4e1e7449d47351f2018633d3f0552a0b98e95b4da002db620060e2408b729f5

Ranks: {'vector': 13, 'bm25': 1, 'rrf': 3, 'cross_encoder': 4}

Scores: {'rrf': 0.13438735177865613, 'cross_encoder': -4.888836860656738}

Title: Nf_dmd — Demanded fan speed

# Nf_dmd — Demanded fan speed

Original table terminology: Demanded fan speed. Unit: rpm. Associated knowledge: FAN. Interpretation: command, not actual speed; compare Nf only if compatible.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

**Rank 4 — PCNfR_dmd — Demanded corrected fan speed — NON-ANNOTATED**

Chunk ID: 0ad996ebc08af656d696be2adcaffa9b5778061ab435354a48189fbe6410e9e2

Ranks: {'vector': 17, 'bm25': 2, 'rrf': 4, 'cross_encoder': 6}

Scores: {'rrf': 0.12037037037037036, 'cross_encoder': -6.395074367523193}

Title: PCNfR_dmd — Demanded corrected fan speed

# PCNfR_dmd — Demanded corrected fan speed

Original table terminology: Demanded corrected fan speed. Unit: rpm as printed; verify. Associated knowledge: FAN. Interpretation: command; correction convention unknown.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

**Rank 5 — Fuel flow, turbine torque and spool speed — réponse transitoire — NON-ANNOTATED**

Chunk ID: ea247362259c3f717827bf60aa3d029796d4df8d9258a7b7b483051e78b4799d

Ranks: {'vector': 2, 'bm25': 19, 'rrf': 5, 'cross_encoder': 2}

Scores: {'rrf': 0.11781609195402298, 'cross_encoder': -4.787530422210693}

Title: Fuel flow, turbine torque and spool speed — réponse transitoire

The rotational dynamics of an engine shaft follow the angular momentum balance:

J × d(omega)/dt = torque_turbine - torque_compressor - torque_other

where J is the shaft moment of inertia and omega is angular velocity.

For shaft speed N expressed in rpm:

dN/dt = 60/(2 × pi × J) × net_torque

When turbine torque exceeds the total resisting torque, the shaft accelerates.

When turbine torque is lower than the total resisting torque, the shaft decelerates.

At steady state, the net torque is zero and rotational speed remains constant.

Constant rotational speed does not imply zero mechanical power. Turbine and compressor powers can be large while their torques remain balanced.

---

## Q094 — How are the high-pressure and low-pressure spools coupled?

Category: operating_conditions
Difficulty: complex
Candidates: 41

### RRF

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Gas turbine component matching and off-design operation**

Chunk ID: 94bfc30ea6b627c70a786eb45745c6ee2326d470575d40150fb79ace4545f301

Ranks: {'vector': 16, 'bm25': 2, 'rrf': 6, 'cross_encoder': 3}

Scores: {'rrf': 0.12179487179487179, 'cross_encoder': 3.9467549324035645}

Gap to top 5: 0.006151256151256154

Title: Gas turbine component matching and off-design operation

# Gas turbine component matching and off-design operation

Gas turbine components operate as a coupled thermodynamic and mechanical system.

The operating point of each component depends on the states of upstream and downstream components, shaft power balances, mass conservation and engine control inputs.

Compressor and turbine performance maps describe the possible operating states of individual components.

Component matching determines a compatible system operating point satisfying mass flow continuity and mechanical power balances.

For a conventional two-spool turbofan, the high-pressure turbine is mechanically coupled to the high-pressure compressor, while the low-pressure turbine drives the fan and low-pressure compressor.

#### Retrieved top 5

**Rank 1 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: b93834489c0110ef2f5dedf0583cfabce386f7c5ac93865ab6b4cb57d36945e4

Ranks: {'vector': 1, 'bm25': 3, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.16783216783216784, 'cross_encoder': 5.3164520263671875}

Title: HPC–HPT interaction — high-pressure spool power balance

# HPC–HPT interaction — high-pressure spool power balance

Documented coupling — Cihangir et al. use a high-pressure spool power balance to calculate turbine outlet conditions in a parametric turbofan cycle (S05, PDF p.4, §3.6, Eq.11). The HPT drives the HPC; the balance includes shaft mechanical efficiency. This is an equilibrium relationship, not a prediction of core speed Nc during a transient. See REL-DYN-TORQUE for the documented transient mechanism.

## Core speed and high-pressure spool dynamics

**Related sensors:** Nc, NRc, T24, T30, P30, Ps30, farB.

The HPT and HPC are mechanically coupled through the high-pressure shaft.

The rotational acceleration of the high-pressure spool depends on the difference between turbine driving torque and compressor resisting torque:

**Rank 2 — Low-pressure spool power balance and T24–T50 coupling — NON-ANNOTATED**

Chunk ID: b124d4b8fcbc0e70cf336dc73586f60a01abd8975e22d8e92862b115552c8414

Ranks: {'vector': 2, 'bm25': 11, 'rrf': 2, 'cross_encoder': 2}

Scores: {'rrf': 0.13095238095238093, 'cross_encoder': 5.296342849731445}

Title: Low-pressure spool power balance and T24–T50 coupling

# Low-pressure spool power balance and T24–T50 coupling

In a conventional direct-drive two-spool turbofan, the low-pressure turbine supplies mechanical power to the fan and low-pressure compressor through the low-pressure shaft.

T24 represents the LPC outlet total temperature, while T50 represents the LPT outlet total temperature.

The steady-state low-pressure shaft power balance can be expressed as:

eta_m × Power_LPT = Power_fan + Power_LPC + Power_accessories

where eta_m represents the mechanical transmission efficiency.

The low-pressure turbine power is approximately:

Power_LPT = mass_flow_gas × (ht_LPT_in - ht50)

The fan power depends on the airflow processed by the fan and its specific enthalpy increase.

**Rank 3 — Fuel flow, turbine torque and spool speed — réponse transitoire — EXPECTED**

Chunk ID: f5e8d972f8c703b409dda76b4921a4068d216799968087dc4dbd309363ecf202

Ranks: {'vector': 7, 'bm25': 4, 'rrf': 3, 'cross_encoder': 5}

Scores: {'rrf': 0.13025210084033612, 'cross_encoder': 3.4981255531311035}

Title: Fuel flow, turbine torque and spool speed — réponse transitoire

Constant rotational speed does not imply zero mechanical power. Turbine and compressor powers can be large while their torques remain balanced.

The high-pressure and low-pressure shafts have separate mechanical balances but remain coupled through the engine gas path.

Nf and Nc describe the corresponding physical rotational speeds.

Successive C-MAPSS operating cycles must not automatically be interpreted as equally spaced physical time measurements in seconds.

A speed variation between operating cycles does not directly provide instantaneous shaft acceleration or net torque without appropriate timing information.

**Rank 4 — HPC–HPT interaction — high-pressure spool power balance — NON-ANNOTATED**

Chunk ID: e149335a31088064309db71901677858aa46223b51f0d962779bd27a54e00056

Ranks: {'vector': 3, 'bm25': 9, 'rrf': 4, 'cross_encoder': 7}

Scores: {'rrf': 0.12955465587044535, 'cross_encoder': 3.0993568897247314}

Title: HPC–HPT interaction — high-pressure spool power balance

The rotational acceleration of the high-pressure spool depends on the difference between turbine driving torque and compressor resisting torque:

J * d(omega)/dt = torque_HPT - torque_HPC - torque_losses

An increase in Nc indicates a positive net accelerating torque over the corresponding physical time interval.

Changes in core speed influence the compressor operating point and can modify pressure ratio, airflow and temperature rise.

However, compressor pressure and temperature are not determined by rotational speed alone. They also depend on corrected airflow, inlet conditions, component health and engine control.

A correlation between Nc and P30 does not establish a unique causal direction.

## High-pressure shaft energy balance

**Rank 5 — Turbine performance maps and HPT–LPT coupling — NON-ANNOTATED**

Chunk ID: 1da7dfec65e831bad22d8b97b3c2f8a31e8db66ef7d0f0c5888f282280486c93

Ranks: {'vector': 17, 'bm25': 1, 'rrf': 5, 'cross_encoder': 4}

Scores: {'rrf': 0.12794612794612795, 'cross_encoder': 3.702352523803711}

Title: Turbine performance maps and HPT–LPT coupling

At fixed inlet temperature and efficiency, increasing the expansion ratio Pt_in/Pt_out increases the extracted specific work.

When turbine flow becomes choked, corrected mass flow may become relatively insensitive to further increases in expansion ratio. This does not imply constant physical mass flow under changing inlet conditions.

The turbine operating point is coupled to compressor power demand, combustion conditions and shaft speed.

Nf and Nc provide information about the rotational speeds of the low-pressure and high-pressure spools.

T50 describes the outlet total temperature of the low-pressure turbine.

The available C-MAPSS measurements do not provide all turbine inlet conditions, expansion ratios or gas mass flows required to identify the exact turbine map operating point.

---

## Q096 — Can T30 be interpreted as flame temperature?

Category: information_limits
Difficulty: simple
Candidates: 47

### RRF

Recall@5: 50.00%
Candidate recall: 100.00%

#### Expected chunks missed

**Combustion, fuel-air ratio and energy balance**

Chunk ID: d52effab2d863c452ddcf9bfd92f72c59f98f39c2e6e4e56b915a7b81ad43c5e

Ranks: {'vector': 9, 'bm25': 30, 'rrf': 11, 'cross_encoder': 4}

Scores: {'rrf': 0.07763157894736841, 'cross_encoder': 2.1686105728149414}

Gap to top 5: 0.031191950464396295

Title: Combustion, fuel-air ratio and energy balance

Using a constant-specific-heat approximation:

cp_air × Tt_in + eta_b × f × LHV
= (1 + f) × cp_gas × Tt_out

At fixed inlet temperature, gas properties and combustion efficiency, increasing fuel-to-air ratio generally increases combustor outlet total temperature within the normal operating range.

T30 represents the HPC outlet total temperature and can approximate the combustor inlet total temperature when intervening effects are negligible.

P30 represents the HPC outlet total pressure. Real combustion produces a total pressure loss, whereas the ideal Brayton cycle assumes constant-pressure heat addition.

#### Retrieved top 5

**Rank 1 — Thermodynamic relationship between HPC outlet and LPT outlet temperatures — NON-ANNOTATED**

Chunk ID: 1a64501172d3ac84b36d642647da4c5a01f0760b853808381ccfc503b6831c78

Ranks: {'vector': 1, 'bm25': 1, 'rrf': 1, 'cross_encoder': 1}

Scores: {'rrf': 0.18181818181818182, 'cross_encoder': 4.6077117919921875}

Title: Thermodynamic relationship between HPC outlet and LPT outlet temperatures

A positive correlation between T30 and T50 is physically compatible with shared thermodynamic influences but does not establish a unique causal relationship.

The difference T50 - T30 must not be interpreted as the temperature rise across the combustion chamber or the temperature drop across a turbine.

**Rank 2 — Combustion, fuel-air ratio and energy balance — EXPECTED**

Chunk ID: ee996a96ad7c10591996a1a9cc48559fccffe49835cd494966d78ef1f26306a0

Ranks: {'vector': 4, 'bm25': 3, 'rrf': 2, 'cross_encoder': 2}

Scores: {'rrf': 0.14835164835164835, 'cross_encoder': 4.297397136688232}

Title: Combustion, fuel-air ratio and energy balance

The C-MAPSS farB variable describes burner fuel-to-air ratio according to the dataset convention. The phi variable describes fuel flow normalized by Ps30 and must not be confused with the equivalence ratio.

The standard sensor set does not directly provide combustor outlet total temperature.

## Interpretation

Combustor inlet temperature, air-to-fuel ratio and pressure ratio affect combustion performance. Aygun reports lower adiabatic flame temperature with increasing AFR in the studied turbofan range; this is not a prediction of T50. Neither farB nor phi directly measures flame temperature. Phi alone does not establish fuel flow direction. T50 also depends on turbine expansion, shaft demand and cooling.

**Rank 3 — Thermodynamic cycle of a turbofan engine — NON-ANNOTATED**

Chunk ID: e280785f22b2f03fe34dcf947557b9ad07b83eb5fa67fbcce6b6a85e404603ef

Ranks: {'vector': 3, 'bm25': 8, 'rrf': 3, 'cross_encoder': 7}

Scores: {'rrf': 0.13247863247863248, 'cross_encoder': 0.5655514001846313}

Title: Thermodynamic cycle of a turbofan engine

However, no universal ordering between T30 and T50 can be established because combustion adds energy between these measurement stations, while the turbines subsequently extract energy.

Spatial temperature differences between engine stations must not be confused with temporal temperature variations across operating cycles.

**Rank 4 — T30 — Total temperature at HPC outlet — NON-ANNOTATED**

Chunk ID: 24b4d0c161b7a86bfdb6362f72b8d8c4220eb55661d00d6de5aa7810afccbd7d

Ranks: {'vector': 2, 'bm25': 12, 'rrf': 4, 'cross_encoder': 3}

Scores: {'rrf': 0.12878787878787878, 'cross_encoder': 3.102015972137451}

Title: T30 — Total temperature at HPC outlet

# T30 — Total temperature at HPC outlet

Original table terminology: Total temperature at HPC outlet. Unit: °R. Associated knowledge: HPC. Interpretation: compression temperature rise; EQ-COMP.

The supplied image table has no bibliographic provenance or definition of the conditions behind its Trend column. Trend arrows are deliberately not imported as universal causal or degradation rules. This variable may be measured, computed or commanded; the table alone does not establish the acquisition method.

**Rank 5 — P30 and Ps30 — HPC outlet total/static pressure — NON-ANNOTATED**

Chunk ID: 1a9710a15bb1dd4334e7aca531305cebbed440d40c96ec0b1be06d61ea19267b

Ranks: {'vector': 10, 'bm25': 7, 'rrf': 5, 'cross_encoder': 14}

Scores: {'rrf': 0.10882352941176471, 'cross_encoder': -0.6310104727745056}

Title: P30 and Ps30 — HPC outlet total/static pressure

If P30 increases faster than Ps30 in relative terms, their ratio increases.

Changes in this pressure ratio may reflect changes in local flow conditions. They do not independently establish changes in mass flow rate, compressor efficiency or component health.
## Local Mach number and thermodynamic state

If P30 and Ps30 represent compatible total and static pressures at the same HPC outlet station, their ratio can be related to the local Mach number.

For a calorically perfect gas:

M = sqrt[2/(gamma - 1) × ((P30/Ps30)^((gamma - 1)/gamma) - 1)]

If T30 represents the corresponding local total temperature, the static temperature can be estimated as:

T_static = T30/[1 + (gamma - 1)/2 × M²]

The local flow velocity is:

V = M × sqrt(gamma × R × T_static)
