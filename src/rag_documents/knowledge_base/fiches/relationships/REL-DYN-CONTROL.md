---
{
  "id": "REL-DYN-CONTROL",
  "title": "Desired fan speed, measured fan speed and fuel flow",
  "scope": "documented model or transient mechanism; not universal C-MAPSS signature",
  "validation_status": "draft",
  "sources": [
    {
      "id": "S18",
      "url": "https://ntrs.nasa.gov/api/citations/20120003211/downloads/20120003211.pdf#page=9",
      "locator": "§2.0, printed p.3"
    }
  ]
}
---
# Desired fan speed, measured fan speed and fuel flow

In the default closed-loop C-MAPSS v2 model, throttle input is converted to desired fan speed. The scheduled fan-speed controller compares desired and measured speed to calculate a fuel-flow adjustment. This is the documented simulator control architecture, not proof that the dataset exposes the complete controller state or a fixed response delay.

Source: S18 — §2.0, printed p.3 — https://ntrs.nasa.gov/api/citations/20120003211/downloads/20120003211.pdf#page=9


## Fan speed demand and tracking error

**Related sensors:** Nf, Nf_dmd, NRf, PCNfR_dmd, Phi.

Nf_dmd represents a fan rotational speed demand, whereas Nf represents actual fan rotational speed.

When both quantities use compatible units and definitions, the tracking error can be expressed as:

speed_error = Nf_dmd - Nf

A positive error indicates that actual fan speed is below the demanded value.

A temporary tracking error may occur during acceleration because shaft inertia prevents an instantaneous response.

Persistent tracking errors may be associated with control limitations, actuator behavior, component performance or measurement errors.

PCNfR_dmd represents a corrected fan speed demand. Its exact scaling and correction convention must be established before comparing it directly with NRf.

A tracking error alone is not sufficient to diagnose a control system fault.