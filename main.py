"""Command-line runner for the FloodSense-TN FastAPI analysis service.

Examples:
  python main.py --district Chennai
  python main.py --all

Requires the same MongoDB configuration as the FastAPI backend. Satellite
imagery is fetched from Microsoft Planetary Computer; no GEE account/key.
"""
import argparse
from backend.services.geodata import list_district_names
from backend.services.analysis import run_district_analysis


def main():
    parser = argparse.ArgumentParser(description="FloodSense-TN district analysis")
    parser.add_argument("--district", help="One Tamil Nadu district name")
    parser.add_argument("--all", action="store_true", help="Run all 38 districts sequentially")
    args = parser.parse_args()
    if not args.district and not args.all:
        parser.error("Provide --district DISTRICT or --all")
    districts = [args.district] if args.district else list_district_names()
    for index, district in enumerate(districts, 1):
        print(f"[{index}/{len(districts)}] Analysing {district} ...", flush=True)
        try:
            result = run_district_analysis(district)
            print(f"  {result.get('risk_level')} | {result.get('flood_pct_current')}% flood", flush=True)
        except Exception as exc:
            print(f"  FAILED: {exc}", flush=True)


if __name__ == "__main__":
    main()
