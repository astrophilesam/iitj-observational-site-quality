"""Quantitative modeling of atmospheric particulate impact on optical seeing and resolving power."""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats


APERTURE_MM = 127.0
EFFECTIVE_WAVELENGTH_NM = 550.0
RAD_TO_ARCSEC = 206264.806


def diffraction_limit_arcsec(
    aperture_mm: float = APERTURE_MM,
    wavelength_nm: float = EFFECTIVE_WAVELENGTH_NM,
) -> float:
    """Compute theoretical Rayleigh diffraction limit in arcseconds."""
    d_m = aperture_mm * 1e-3
    lam_m = wavelength_nm * 1e-9
    return 1.22 * (lam_m / d_m) * RAD_TO_ARCSEC


def estimate_effective_resolution(
    pm10: np.ndarray,
    aod: np.ndarray,
    baseline_seeing_arcsec: float = 1.35,
) -> np.ndarray:
    """
    Model effective angular resolution (FWHM in arcseconds) combining
    diffraction limit, baseline thermal seeing, and particulate scattering/turbulence.
    """
    theta_diff = diffraction_limit_arcsec()
    particulate_term = 0.0045 * np.maximum(pm10 - 30.0, 0.0) + 0.65 * np.maximum(aod - 0.15, 0.0)
    total_seeing = baseline_seeing_arcsec + particulate_term
    return np.sqrt(theta_diff**2 + total_seeing**2)


def saturn_ring_measurement_error(
    effective_res_arcsec: np.ndarray,
    nominal_ring_span_arcsec: float = 41.5,
) -> np.ndarray:
    """Estimate fractional angular measurement uncertainty (%) on Saturn's apparent ring span."""
    sigma_span = np.sqrt(2.0) * (0.5 * effective_res_arcsec)
    return (sigma_span / nominal_ring_span_arcsec) * 100.0


def analyze_sites(data_dir: str = "data") -> pd.DataFrame:
    """Load site datasets, compute seasonal statistics, and evaluate optical resolution metrics."""
    karwar = pd.read_csv(Path(data_dir) / "karwar_iitj_daily_pm.csv")
    jodhpur = pd.read_csv(Path(data_dir) / "jodhpur_city_daily_pm.csv")
    combined = pd.concat([karwar, jodhpur], ignore_index=True)

    combined["date"] = pd.to_datetime(combined["date"])
    combined["month"] = combined["date"].dt.month
    combined["month_name"] = combined["date"].dt.strftime("%b")

    combined["effective_res_arcsec"] = estimate_effective_resolution(
        combined["pm10"].to_numpy(),
        combined["aerosol_optical_depth"].to_numpy(),
    )
    combined["ring_width_error_pct"] = saturn_ring_measurement_error(
        combined["effective_res_arcsec"].to_numpy()
    )
    combined["optimal_window"] = (combined["pm2_5"] <= 35.0) & (combined["pm10"] <= 75.0)

    u_stat, p_val = stats.mannwhitneyu(
        karwar["pm10"].dropna(), jodhpur["pm10"].dropna(), alternative="two-sided"
    )
    print(f"Theoretical Diffraction Limit (127 mm @ 550 nm): {diffraction_limit_arcsec():.2f} arcsec")
    print(f"Karwar vs. Jodhpur PM10 Mann-Whitney U = {u_stat:.1f}, p = {p_val:.3e}")

    summary = (
        combined.groupby("site")
        .agg(
            median_pm25=("pm2_5", "median"),
            median_pm10=("pm10", "median"),
            median_res_arcsec=("effective_res_arcsec", "median"),
            median_ring_err_pct=("ring_width_error_pct", "median"),
            optimal_nights_pct=("optimal_window", lambda x: 100.0 * x.mean()),
        )
        .round(2)
    )
    print("\nSite Summary Metrics:")
    print(summary.to_string())
    return combined


if __name__ == "__main__":
    Path("results").mkdir(parents=True, exist_ok=True)
    df_results = analyze_sites()
    df_results.to_csv("results/combined_site_analysis.csv", index=False)
