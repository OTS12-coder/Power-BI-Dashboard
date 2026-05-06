SELECT COUNT(*) FROM weather_data;

SELECT COUNT(DISTINCT "Location") FROM weather_data;

SELECT "Location", AVG("Temp3pm") AS avg_temp
FROM weather_data
GROUP BY "Location"
ORDER BY avg_temp DESC;

SELECT "RainTomorrow", COUNT(*)
FROM weather_data
GROUP BY "RainTomorrow";

SELECT
    "Location",
    AVG("Temp3pm") AS avg_temp,
    RANK() OVER (ORDER BY AVG("Temp3pm") DESC) AS rank
FROM weather_data
GROUP BY "Location";