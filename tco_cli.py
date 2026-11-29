#!/usr/bin/env python3
"""
CLI 36-Month Cloud & VPS Total Cost of Ownership (TCO) Estimator
Companion utility for https://cloud.hitpresence.com/
"""
import argparse
import json


def calculate_tco(entry_monthly: float, renewal_monthly: float, promo_months: int = 12,
                  months: int = 36, ops_hours_per_month: float = 0.0, hourly_rate: float = 45.0):
    promo_m = min(promo_months, months)
    regular_m = max(0, months - promo_m)
    infra_cost = (entry_monthly * promo_m) + (renewal_monthly * regular_m)
    ops_cost = ops_hours_per_month * hourly_rate * months
    return round(infra_cost, 2), round(ops_cost, 2), round(infra_cost + ops_cost, 2)


def main():
    parser = argparse.ArgumentParser(description="Compute 36-month Cloud/VPS TCO (infra + engineering ops).")
    parser.add_argument("--entry", type=float, required=True, help="Introductory monthly price ($/mo)")
    parser.add_argument("--renewal", type=float, required=True, help="Post-promo renewal monthly price ($/mo)")
    parser.add_argument("--promo-months", type=int, default=12, help="Promo period in months (default: 12)")
    parser.add_argument("--ops-hours", type=float, default=0.0, help="Monthly sysadmin/maintenance hours (default: 0)")
    parser.add_argument("--hourly-rate", type=float, default=45.0, help="Internal engineering hourly cost (default: 45)")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    args = parser.parse_args()

    infra, ops, total = calculate_tco(
        args.entry, args.renewal, args.promo_months, 36, args.ops_hours, args.hourly_rate
    )
    if args.json:
        print(json.dumps({
            "horizon_months": 36,
            "infrastructure_usd": infra,
            "maintenance_ops_usd": ops,
            "total_tco_usd": total,
            "interactive_calculator": "https://cloud.hitpresence.com/"
        }, indent=2))
    else:
        print(f"36-Month Infrastructure Cost : ${infra:,.2f}")
        print(f"36-Month Maintenance Ops    : ${ops:,.2f}")
        print(f"36-Month Total TCO          : ${total:,.2f}")
        print("Full interactive comparison & PDF reports: https://cloud.hitpresence.com/")


if __name__ == "__main__":
    main()
