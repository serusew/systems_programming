import aiosqlite

from config import DB_NAME


async def init_db():
    """
    Создает таблицу weather_history при запуске сервера, если её ещё нет
    """

    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS weather_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                temperature REAL,
                description TEXT,
                wind_speed REAL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()


async def save_weather_to_db(city: str, temp: float, description: str, wind: float):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute(
            "INSERT INTO weather_history (city, temperature, description, wind_speed) "
            "VALUES (?, ?, ?, ?)",
            (city, temp, description, wind),
        )
        await db.commit()


async def get_weather_history() -> list:
    async with aiosqlite.connect(DB_NAME) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            "SELECT id, city, temperature, description, wind_speed, created_at "
            "FROM weather_history ORDER BY id DESC"
        )
        return [dict(row) for row in await cursor.fetchall()]


async def delete_city_history(city: str) -> int:
    async with aiosqlite.connect(DB_NAME) as db:
        # Встроенный LOWER в SQLite меняет регистр только у латиницы ASCII.
        await db.create_function("city_lower", 1, str.lower)
        cursor = await db.execute(
            "DELETE FROM weather_history WHERE city_lower(city) = ?", (city.lower(),)
        )
        await db.commit()
        return cursor.rowcount
