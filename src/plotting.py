"""Generate publication-quality figures for observational site quality and Saturn ring resolution."""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from src.seeing_analysis import diffraction_limit_arcsec


def generate_plots(results_csv: str = "results/combined_site_analysis.csv", out_dir: str = "results") -> None:
    """Create seasonal particulate comparison and Saturn ring-width error plots."""
    df = pd.read_csv(results_csv)
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    plt.rcParams.update({"font.size": 11, "axes.grid": True, "grid.alpha": 0.3})

    fig, axes = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    for site, grp in df.groupby("site"):
        monthly = grp.groupby("month_name")[["pm2_5", "pm10"]].median().reindex(month_order)
        axes[0].plot(monthly.index, monthly["pm2_5"], marker="o", linewidth=2, label=site)
        axes[1].plot(monthly.index, monthly["pm10"], marker="s", linewidth=2, label=site)

    axes[0].axhline(35.0, color="gray", linestyle="--", linewidth=1, label="Low-Dust Threshold (35 µg/m³)")
    axes[0].set_ylabel("Median PM2.5 (µg/m³)")
    axes[0].set_title("Seasonal Particulate Matter Comparison: IIT Jodhpur (Karwar) vs. Jodhpur City")
    axes[0].legend()

    axes[1].axhline(75.0, color="gray", linestyle="--", linewidth=1, label="Low-Dust Threshold (75 µg/m³)")
    axes[1].set_ylabel("Median PM10 (µg/m³)")
    axes[1].set_xlabel("Month")
    axes[1].legend()

    plt.tight_layout()
    fig.savefig(out_path / "pm_seasonal_comparison.png", dpi=300)
    plt.close(fig)

    fig, ax1 = plt.subplots(figsize=(9, 5))
    karwar = df[df["site"].str.contains("Karwar")]

    sc = ax1.scatter(
        karwar["pm10"],
        karwar["effective_res_arcsec"],
        c=karwar["ring_width_error_pct"],
        cmap="viridis",
        alpha=0.65,
        edgecolors="none",
    )
    ax1.axhline(
        diffraction_limit_arcsec(),
        color="crimson",
        linestyle="--",
        linewidth=1.5,
        label=f"127 mm Diffraction Limit ({diffraction_limit_arcsec():.2f}\")",
    )
    ax1.set_xlabel("Daily Mean PM10 Concentration (µg/m³)")
    ax1.set_ylabel("Effective Angular Resolution FWHM (arcsec)")
    ax1.set_title("Particulate Loading vs. Angular Resolution & Saturn Ring Measurement Error (Karwar)")
    ax1.legend(loc="upper left")

    cbar = plt.colorbar(sc, ax=ax1)
    cbar.set_label("Saturn Ring Span Measurement Uncertainty (%)")

    plt.tight_layout()
    fig.savefig(out_path / "saturn_ring_resolution_impact.png", dpi=300)
    plt.close(fig)
    print("Saved plots to results/pm_seasonal_comparison.png and results/saturn_ring_resolution_impact.png")


if __name__ == "__main__":
    generate_plots()
