# Egypt Used Car Price Prediction

End-to-end data project on Egyptian used-car listings (2026): data cleaning, exploratory analysis, machine learning, a Streamlit price app, SQL analysis and a Power BI dashboard.

## Dataset
- Source: Egypt Used Cars dataset (Kaggle), listings from Hatla2ee, ContactCars and Dubizzle Egypt, scraped August 2026.
- About 23,910 listings after cleaning.
- Main columns: brand, model, year, mileage_km, transmission, fuel, governorate, price_egp.

## Project structure
- car_price_notebook.ipynb: cleaning, EDA, modelling
- app.py + run.bat: Streamlit price prediction app
- cars.db, queries.sql: SQL analysis (SQLite)
- car_dashboard.pbix + dashboard.png: Power BI dashboard
- requirements.txt

## 1. Machine learning
| Model | R2 | MAE |
|---|---|---|
| Linear Regression | 0.82 | - |
| Gradient Boosting | 0.93 | about 227,000 EGP |

Permutation importance: car age (0.63) and brand (0.40) are the strongest price drivers.

## 2. Streamlit app
Enter brand, model, year, mileage, transmission and fuel to get an estimated price.
Run: double-click run.bat, or
    pip install -r requirements.txt
    streamlit run app.py

## 3. SQL analysis
- Most expensive brands by average price: Land Rover, Mercedes-Benz, Audi, BMW.
- Toyota average price by age: 2.94M EGP (0-2 years), 2.17M (3-5), 1.45M (6-10), 605K (11+ years).

## 4. Power BI dashboard
Charts: average price by brand, average price by car age, average price by governorate, fuel type split, total listings card and a brand slicer.
Brands and governorates with few listings are filtered out so the averages stay meaningful.

![Dashboard](dashboard.png)

## Limitations
- Prices are asking prices, not final sale prices.
- Predictions are weaker for very expensive cars and brands with few listings.
- Some data quirks remain (duplicate model names such as "3 Model" and "Model 3").

## Tools
Python (pandas, scikit-learn, Streamlit), SQL (SQLite), Power BI.

Dataset credit: "Egypt Used Cars (until Aug 2026)" by horiaradwan on Kaggle (Apache 2.0). Prices are asking prices from August 2026 listings, not final sale prices.