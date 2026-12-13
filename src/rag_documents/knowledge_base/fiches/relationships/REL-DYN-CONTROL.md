---
{
  "id": "REL-DYN-CONTROL",
  "title": "Desired fan speed, measured fan speed and fuel flow",
  "scope": "documented model or transient mechanism; not universal C-MAPSS signature",
  "validation_status": "draft_source_reviewed",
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
