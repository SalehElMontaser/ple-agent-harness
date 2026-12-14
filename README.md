# OmniEng-PLE: Deterministic Multi-Agent & Physics-Verified Harness for Physical-Engineering's Last Exam

Built for the **Google - Agent Harness on Physical-Engineering's Last Exam ($400,000 Kaggle Competition)** by Saleh El-Montaser Bellah Saleh (Faculty of Engineering, Université Française d'Égypte - UFE).

## Overview
Standard frontier language models score below 50% on **Physical-Engineering's Last Exam (PLE)** due to four compounding failure modes over 6-hour long-horizon engineering tasks:
1. **Dimensional & Unit-Conversion Drift** (mixing Imperial `kip/ft` with SI `kN/m` across multi-sheet calculations).
2. **Multimodal CAD & PDF Spatial Blindness** (missing callout tolerances across 50-file drawing packages).
3. **Code-Clause Hallucination** (misapplying AISC 360-16, ASCE 7, NEC, or Darcy-Weisbach equations).
4. **Unverified Deliverable Emission** (producing un-evaluated Excel formulas or non-watertight DXF/IFC files).

**OmniEng-PLE** solves these bottlenecks through a **4-Stage Closed-Loop Engineering Harness** compatible with all Google-sponsored models (`google-cloud/gemini-2.5-pro`, `claude-opus`, `gemma`, and `gpt-oss`):
* `submission.yaml` - Official PLE harness configuration and sponsored-model routing manifest.
* `harness.py` - Main long-horizon orchestrator with epistemic state-ledger checkpointing, multimodal PDF/CAD cropping, and cost-aware model cascading.
* `ple_physics_verifier.py` - Sandboxed deterministic physics & deliverable auditor (AISC 360-16 structural beam/LTB checks, ASCE-7 seismic base shear, NEC feeder ampacity/voltage-drop, Colebrook-White / Darcy-Weisbach hydraulic loss, and `openpyxl` formula cache validation).

## Quick Start & Kit Validation
To validate the container, smoke task, and MCP tool bridge using the official `google-research/ple` evaluation kit:

    uv run python -m kit check ../ple-agent-harness
    uv run python eval/run.py ../ple-agent-harness
    uv run python -m kit artifacts ../ple-agent-harness

## License
* **Source Code (`harness.py`, `ple_physics_verifier.py`, `submission.yaml`):** MIT License.
* **Kaggle Writeup & Documentation:** Creative Commons Attribution 4.0 International (CC BY 4.0).
