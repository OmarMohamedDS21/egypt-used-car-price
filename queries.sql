-- Top brands by average price
SELECT brand,
       COUNT(*) AS listings,
       ROUND(AVG(price_egp)) AS avg_price,
       ROUND(AVG(age), 1) AS avg_age
FROM cars
GROUP BY brand
HAVING COUNT(*) >= 100
ORDER BY avg_price DESC
LIMIT 10;

-- Toyota price by age group
SELECT CASE WHEN age <= 2 THEN '0-2 years'
            WHEN age <= 5 THEN '3-5 years'
            WHEN age <= 10 THEN '6-10 years'
            ELSE '11+ years' END AS age_group,
       COUNT(*) AS listings,
       ROUND(AVG(price_egp)) AS avg_price,
       ROUND(AVG(mileage_km)) AS avg_km
FROM cars
WHERE brand = 'Toyota'
GROUP BY age_group
ORDER BY MIN(age);
