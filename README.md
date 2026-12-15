# Observational Site Quality & Atmospheric Particulate Matter Analysis (IIT Jodhpur)

Quantitative evaluation of local aerosol loading ($\\text{PM}_{2.5}$ and $\\text{PM}_{10}$) across the **IIT Jodhpur (Karwar)** and **Jodhpur** region, and its impact on optical seeing and angular resolving power for planetary observations (specifically telescopic measurements of Saturn's ring width).

## Motivation
Desert-margin observing sites experience strong seasonal dust variability that degrades atmospheric transparency and angular resolution. Initiated alongside observational sessions with **Nexus (Astronomy Club, IIT Jodhpur)** using a 127 mm ($f/7.1$) Newtonian reflector, this project quantifies optimal low-dust observing windows and models resolution limits for planetary imaging.

## Key Quantitative Findings
- - **Diffraction vs. Seeing-Limited Regime:** While the 127 mm reflector achieves a theoretical diffraction limit of **$1.09''$**, regional particulate loading and thermal seeing yield a median effective angular resolution of **$1.97''**.
- - **Particulate Baseline & Observing Windows:** Across the 669-day window (Jan 2025 - Oct 2026), regional daily medians are **%24.89\ \\text{\\mu g/m}^3$** ($\\text{PM}_{2.5}$) and **%57.43\ \\text{\\mu g/m}^3$** ($\\text{PM}_{10}$), with **$49.93\%$** of nights meeting low-dust observing thresholds.
- - **Saturn Ring Measurement Uncertainty:** Under median aerosol conditions, seeing-induced edge blur introduces a **%3.36\%$** baseline angular uncertainty across Saturn's ring span.

![Seasonal PM2.5 and PM10 Comparison](results/pm_seasonal_comparison.png)

![Saturn Ring Resolution Impact](results/saturn_ring_resolution_impact.png)

## Repository Structure
- ` src/fetch_data.py` — Reproducible data ingestion pipeline querying daily particulate and AOD time series.
- ` src/seeing_analysis.py` — Modular functions modeling diffraction limits, seeing degradation, and Saturn ring-span uncertainty.
- ` src/plotting.py` — Publication-grade Matplotlib visualizations saved to `results/`.
- ` data/` — Daily CUS datasets for Karwar (IIT Jodhpur) and Jodhpur City.
- ` results/` — Generated summary metrics (`combined_site_analysis.csv`) and high-resolution figures.

## Author
**Shubham Gupta** — M.Sc. Physics, Indian Institute of Technology (IIT) Jodhpur
