# OVi Traversability Scenarios (`ovi-traversability-scenarios`)

Apache-2.0 declarative JSON Schema, reference scenarios, and zero-dependency validator from **OVi Robotics (`www.ovi.global` / 原一智能)** for modeling real brownfield mobile-robot routes—covering **50°C outdoor-to-indoor transitions, doorway thresholds, uneven paving, continuous stairs without elevator/lift-control retrofits, and dual-shift modular payloads**.

> **Principle**: *One brain. Many forms.* Site topology, route acceptance gates, and safety rules belong to the facility—not to a single robot vendor.

## Why This Repository Exists
Brownfield sites (data centre grey spaces, district cooling plants, industrial plants, and multi-building commercial estates across Dubai, Singapore, and APAC) rarely fail on flat lab corridors. They stall on:
1. **Elevator / BMS retrofit CapEx** required to move wheeled robots between floors.
2. **Outdoor-to-indoor transitions** (sunlit doorways, threshold lips, uneven paving, 50°C ambient heat).
3. **Payload-coupled traversability** (swapping a quick-release Day Shift cargo box `08:00–22:00` with a Night Shift thermal/optical inspection rig `22:00–08:00`).
4. **Single-OEM lock-in** when site maps and task workflows cannot transfer across chassis.

This repository encodes those operational constraints cleanly so robotics systems integrators and O&M engineering teams can validate route contracts before running a **14-day single-route OVi Rapid Pilot**.

## Repository Structure
```text
ovi-traversability-scenarios/
├── schemas/
│   └── traversability-route-constraint.schema.json  # Draft 2020-12 JSON Schema
├── scenarios/
│   └── 50c-outdoor-indoor-no-lift-retrofit.yaml     # Reference UAE/APAC multi-floor scenario
├── validate.py                                      # Zero-dependency Python validator
├── .github/workflows/validate.yml                   # Automated CI verification
└── LICENSE                                          # Apache-2.0
```

## Quick Validation
```bash
python validate.py
```

## Guardrails & Transparency
- **No proprietary leaks**: Contains zero OVi BRAIN weights, internal SDK binaries, or customer site maps.
- **No guessed hardware specs**: Physical limits and per-model form factors (`Unitree As2-W`, `Unitree A2-W`, `GENISOM L1`, `GENISOM M1`, and all 7 supported OEMs) are parameterized for verified OEM datasheet & 14-day pilot acceptance inputs rather than hardcoded assumptions.

## Resources
- Interactive Estimator (Hugging Face Space): `https://huggingface.co/spaces/ovi-global/ovi-traversability-route-risk-estimator`
- Wheel-Legged vs. Wheeled Comparison: [www.ovi.global/compare/wheel-legged-vs-wheeled/](https://www.ovi.global/compare/wheel-legged-vs-wheeled/?utm_source=github_org&utm_medium=opensource&utm_campaign=2026-12-12_m01_m02_launch)
- Contact: `hello@ovi.global` · Offices: Singapore, Dubai, Beijing, Hangzhou
- License: **Apache-2.0**
