Python
import numpy as np
import pandas as pd


def generate_student_performance(output_path: str = "student_performance.csv") -> pd.DataFrame:
    rng = np.random.default_rng(55)
    n = 1200
    students = pd.DataFrame({
        "student_id": range(1, n + 1),
        "county": rng.choice(["Nairobi", "Kisumu", "Nakuru", "Mombasa", "Nyeri", "Turkana"], n),
        "school_type": rng.choice(["Public", "Private"], n, p=[0.75, 0.25]),
        "gender": rng.choice(["F", "M"], n),
        "attendance_rate": rng.beta(8, 2, n).round(2),
        "study_hours": rng.gamma(2.5, 2.0, n).round(1),
    })
    base = (
        35
        + 30 * students["attendance_rate"]
        + 2.2 * students["study_hours"]
        + np.where(students["school_type"] == "Private", 6, 0)
    )
    students["math"] = (base + rng.normal(0, 8, n)).clip(0, 100).round(0)
    students["english"] = (base + rng.normal(3, 7, n)).clip(0, 100).round(0)
    students["science"] = (base + rng.normal(-2, 9, n)).clip(0, 100).round(0)
    students.to_csv(output_path, index=False)
    return students


def generate_duka_electronics(output_path: str = "duka_sales.csv") -> pd.DataFrame:
    rng = np.random.default_rng(2026)
    n = 1000
    branches = ["Nairobi CBD", "Westlands", "Mombasa", "Kisumu", "Nakuru", "Eldoret"]
    categories = ["Smartphones", "Laptops", "Audio", "TV & Appliances", "Accessories"]
    channels = ["In-Store", "Online"]
    dates = pd.date_range("2026-01-01", "2026-09-30", periods=n)
    order_dates = rng.choice(dates, size=n)

    unit_prices = {
        "Smartphones": 38000,
        "Laptops": 85000,
        "Audio": 9500,
        "TV & Appliances": 54000,
        "Accessories": 3500,
    }
    chosen_cat = rng.choice(categories, size=n, p=[0.30, 0.20, 0.15, 0.20, 0.15])
    quantities = rng.integers(1, 5, size=n)
    base_prices = np.array([unit_prices[c] for c in chosen_cat])
    discount_pct = rng.choice([0.0, 0.05, 0.10, 0.15], size=n, p=[0.55, 0.20, 0.15, 0.10])
    revenue = (base_prices * quantities * (1 - discount_pct)).round(0)

    duka = pd.DataFrame({
        "order_id": [f"ORD-{i:04d}" for i in range(1, n + 1)],
        "order_date": pd.to_datetime(order_dates).strftime("%Y-%m-%d"),
        "branch": rng.choice(branches, size=n),
        "category": chosen_cat,
        "channel": rng.choice(channels, size=n, p=[0.65, 0.35]),
        "quantity": quantities,
        "discount_pct": discount_pct,
        "revenue_kes": revenue,
    })
    duka.to_csv(output_path, index=False)
    return duka


if __name__ == "__main__":
    generate_student_performance()
    generate_duka_electronics()
