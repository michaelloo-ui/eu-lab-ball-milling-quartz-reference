#!/usr/bin/env python3
"""Planetary Ball Mill Grinding Media Charge & Ball Count Calculator (MIT License)."""
import argparse
import math

DENSITY_G_CM3 = {
    "ysz": 6.0,      # 3Y-TZP 95 wt% ZrO2
    "alumina": 3.9,  # 99.5% Al2O3
    "agate": 2.65,   # Natural Agate
    "wc": 14.9,      # Tungsten Carbide WC-Co
}


def calc_charge(jar_ml: float, material: str, ball_mm: float, fill_pct: float = 35.0) -> dict:
    rho = DENSITY_G_CM3[material]
    packing = 0.60
    ball_mass_g = jar_ml * (fill_pct / 100.0) * packing * rho
    d_cm = ball_mm / 10.0
    single_ball_g = rho * (math.pi / 6.0) * (d_cm ** 3)
    ball_count = round(ball_mass_g / single_ball_g)
    max_feed_ml = round(jar_ml * 0.33, 1)
    return {
        "jar_volume_ml": jar_ml,
        "material": material,
        "true_density_g_cm3": rho,
        "ball_diameter_mm": ball_mm,
        "fill_ratio_pct": fill_pct,
        "recommended_media_mass_g": round(ball_mass_g, 1),
        "approx_ball_count": ball_count,
        "max_sample_feed_ml": max_feed_ml,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Compute planetary ball mill grinding media charge mass and ball count.")
    p.add_argument("--jar-ml", type=float, default=250.0)
    p.add_argument("--material", choices=list(DENSITY_G_CM3), default="ysz")
    p.add_argument("--ball-mm", type=float, default=5.0)
    p.add_argument("--fill-pct", type=float, default=35.0)
    a = p.parse_args()
    for k, v in calc_charge(a.jar_ml, a.material, a.ball_mm, a.fill_pct).items():
        print(f"{k}: {v}")
