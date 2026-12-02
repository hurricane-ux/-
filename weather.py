import requests

WEATHER_TEXT = {
    0: "晴",
    1: "大部晴朗",
    2: "多云",
    3: "阴",
    45: "有雾",
    48: "雾凇",
    51: "毛毛雨",
    53: "毛毛雨",
    55: "毛毛雨",
    61: "小雨",
    63: "中雨",
    65: "大雨",
    71: "小雪",
    73: "中雪",
    75: "大雪",
    80: "阵雨",
    81: "阵雨",
    82: "强阵雨",
    95: "雷暴",
}

RAIN_CODES = {51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82}
SNOW_CODES = {71, 73, 75, 77, 85, 86}


def get_weather(city):
    # 1. 城市名 → 经纬度
    geo_response = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1, "language": "zh", "format": "json"},
        timeout=10,
    )
    geo_response.raise_for_status()
    results = geo_response.json().get("results", [])

    if not results:
        return f"没有找到城市：{city}"

    place = results[0]
    latitude = place["latitude"]
    longitude = place["longitude"]

    # 2. 经纬度 → 天气
    weather_response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,apparent_temperature,weather_code",
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
            "timezone": "auto",
            "forecast_days": 1,
        },
        timeout=10,
    )
    weather_response.raise_for_status()
    data = weather_response.json()

    current = data["current"]
    daily = data["daily"]

    temperature = current["temperature_2m"]
    apparent = current["apparent_temperature"]
    code = current["weather_code"]
    high = daily["temperature_2m_max"][0]
    low = daily["temperature_2m_min"][0]
    rain_probability = daily["precipitation_probability_max"][0]

    suggestions = []

    if code in RAIN_CODES or rain_probability >= 50:
        suggestions.append("可能下雨，记得带伞。")
    if code in SNOW_CODES:
        suggestions.append("可能下雪，注意保暖和路面湿滑。")
    if low <= 10:
        suggestions.append("早晚较冷，建议加厚外套。")
    elif low <= 18:
        suggestions.append("早晚有凉意，建议带一件薄外套。")
    if high - low >= 8:
        suggestions.append("昼夜温差较大，适合分层穿衣。")

    if not suggestions:
        suggestions.append("天气较平稳，按日常穿着即可。")

    weather_text = WEATHER_TEXT.get(code, "未知天气")

    return (
        f"{place['name']}：{weather_text}，当前 {temperature}°C，"
        f"体感 {apparent}°C，今日 {low}～{high}°C，"
        f"降水概率 {rain_probability}%。\n"
        f"提醒：{' '.join(suggestions)}"
    )