def calculate_general_stats(records: list) -> dict:
    if not records:
        return {"message": "Нет данных для анализа"}

    hottest = max(records, key=lambda row: row["temperature"])
    coldest = min(records, key=lambda row: row["temperature"])
    windiest = max(records, key=lambda row: row["wind_speed"])
    average = sum(row["temperature"] for row in records) / len(records)
    return {
        "total_records": len(records),
        "avg_temperature": round(average, 1),
        "hottest": {"city": hottest["city"], "temperature": hottest["temperature"]},
        "coldest": {"city": coldest["city"], "temperature": coldest["temperature"]},
        "windiest": {"city": windiest["city"], "wind_speed": windiest["wind_speed"]},
    }


def get_city_summary(records: list, city: str) -> dict:
    temperatures = [
        row["temperature"] for row in records if row["city"].lower() == city.lower()
    ]
    if not temperatures:
        return {"message": f"Нет данных по городу {city}"}

    average = sum(temperatures) / len(temperatures)
    if average < 0:
        advice = "Одевайтесь тепло, на улице мороз!"
    elif average <= 15:
        advice = "Прохладно, лучше взять куртку."
    else:
        advice = "Тепло, можно идти налегке."

    return {
        "city": city,
        "total_records": len(temperatures),
        "avg_temperature": round(average, 1),
        "min_temperature": min(temperatures),
        "max_temperature": max(temperatures),
        "advice": advice,
    }
