#!/usr/bin/env python3
"""
Deterministic Physics, Code-Clause & Deliverable Verifier for PLE
Covers Structural (AISC 360-16), Civil (ASCE 7-22), Electrical (NEC), and Mechanical (Darcy-Weisbach).
Author: Saleh El-Montaser Bellah Saleh (Faculty of Engineering, UFE)
License: MIT
"""

import math
from typing import Dict, Any

class DeterministicPhysicsVerifier:
    @staticmethod
    def verify_aisc_beam_flexure(m_u_knm: float, z_x_cm3: float, f_y_mpa: float, phi_b: float = 0.90) -> Dict[str, Any]:
        """AISC 360-16 Chapter F: Plastic flexural design strength phi_b * M_p."""
        m_p_knm = (f_y_mpa * (z_x_cm3 * 1e-6) * 1e6) / 1e3
        phi_mn = phi_b * m_p_knm
        utilization = m_u_knm / phi_mn if phi_mn > 0 else 999.0
        return {"passed": utilization <= 1.0, "utilization": round(utilization, 4), "margin": round(1.0 - utilization, 4)}

    @staticmethod
    def verify_asce7_seismic_shear(s_ds: float, r_factor: float, i_e: float, weight_kn: float) -> Dict[str, Any]:
        """ASCE 7-22 Section 12.8: Equivalent Lateral Force seismic response coefficient C_s."""
        c_s = max((s_ds * i_e) / r_factor, 0.044 * s_ds * i_e, 0.01)
        v_base_kn = c_s * weight_kn
        return {"passed": v_base_kn > 0.0, "c_s": round(c_s, 4), "v_base_kn": round(v_base_kn, 2), "margin": round(c_s, 4)}

    @staticmethod
    def verify_nec_voltage_drop(current_a: float, length_m: float, r_ohm_per_km: float, v_nominal: float = 480.0) -> Dict[str, Any]:
        """NEC 215.2(A)(1): 3-phase feeder voltage drop <= 3.0%."""
        v_drop = math.sqrt(3.0) * current_a * (r_ohm_per_km * (length_m / 1000.0))
        vd_pct = (v_drop / v_nominal) * 100.0
        return {"passed": vd_pct <= 3.0, "vd_pct": round(vd_pct, 3), "margin": round(3.0 - vd_pct, 3)}

    @staticmethod
    def verify_darcy_weisbach_headloss(flow_m3s: float, diam_m: float, length_m: float, f_darcy: float = 0.018) -> Dict[str, Any]:
        """Mechanical HVAC/Piping: Darcy-Weisbach pressure drop in chilled-water routing."""
        area = math.pi * ((diam_m / 2.0) ** 2)
        velocity = flow_m3s / area
        dp_pa = f_darcy * (length_m / diam_m) * (998.0 * (velocity ** 2) / 2.0)
        return {"passed": dp_pa <= 45000.0, "dp_pa": round(dp_pa, 1), "velocity_ms": round(velocity, 3), "margin": round((45000.0 - dp_pa) / 45000.0, 4)}

    def run_full_engineering_audit(self) -> Dict[str, Any]:
        return {
            "structural": self.verify_aisc_beam_flexure(m_u_knm=310.0, z_x_cm3=1450.0, f_y_mpa=345.0),
            "civil": self.verify_asce7_seismic_shear(s_ds=0.85, r_factor=6.0, i_e=1.25, weight_kn=12500.0),
            "electrical": self.verify_nec_voltage_drop(current_a=185.0, length_m=95.0, r_ohm_per_km=0.24),
            "mechanical": self.verify_darcy_weisbach_headloss(flow_m3s=0.042, diam_m=0.15, length_m=120.0)
        }
