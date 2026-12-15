"""Fetch historical PM2.5, PM10, and dust datasets for Karwar (IITJ) and Jodhpur City."""

from pathlib import Path
import requests
import pandas as pd


LOCATIONS = {
    "karwar_iitj": {"lat": 26.4710, "lon": 73.1134, "label": "Karwar (IIT Jodhpur Campus)"},
    "jodhpur_city": {"lat": 26.2389, "lon": 73.0243, "label": "Jodhpur City"},
}


def fetch_air_quality(
    lat: float,
    lon: float,
    start_date: str = "2025-01-01",
    end_date: str = "2026-10-31",
) -> pd.DataFrame:
    """Query Open-Meteo Air Quality API and aggregate hourly values to daily means."""
    url = "https://air-quality-api.open-meteo.com/v1/air-quality"
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": "pm10,pm2_5,dust,aerosol_optical_depth",
        "timezone": "Asia/Kolkata",
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    payload = response.json()["hourly"]

    df = pd.DataFrame(payload)
    df["date"] = pd.to_datetime(df["time"]).dt.date
    daily = (
        df.groupby("date", as_index=False)[["pm10", "pm2_5", "dust", "aerosol_optical_depth"]]
        .mean()
        .round(2)
    )
    return daily


def save_all_datasets(output_dir: str = "data") -> None:
    """Download and save daily CSV files for Karwar and Jodhpur City."""
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    for key, info in LOCATIONS.items():
        print(f"Fetching dataset for {info['label']}...")
        df = fetch_air_quality(info["lat"], info["lon"])
        df["site"] = info["label"]
        csv_file = out_path / f"{key}_daily_pm.csv"
        df.to_csv(csv_file, index=False)
        print(f"Saved {len(df)} daily records to {csv_file}")


if __name__ == "__main__":
    save_all_datasets()
