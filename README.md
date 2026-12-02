
House Price Prediction Web App

A full-stack machine learning web application built with Flask, scikit-learn, HTML, and CSS that predicts residential property prices across 44 cities in King County, Washington.

Overview

This project serves a trained LinearRegression model (scikit-learn==1.6.1) through a clean, responsive web interface. Users can input property specifications and select a city from a dropdown menu to receive instant market price estimates.

Features

• Interactive Web Interface: Clean, responsive form built with HTML5 and CSS3.
• 13 Property Features: Accepts structural, spatial, condition, and location attributes.
• Built-in City Encoding: Automatically maps 44 cities (from Algona to Yarrow Point) to their corresponding numerical encodings (0–43).
• Input Persistence: Retains submitted form values after prediction for easy what-if comparisons.
• Error Handling: Validates inputs and displays clear error messages if invalid values are submitted.

Tech Stack

• Backend: Python, Flask
• Machine Learning: scikit-learn (1.6.1), pandas, NumPy
• Frontend: HTML5, CSS3 (Jinja2 templating)

Project Structure

Show Code
Download diagram SVG

Input Features

The model expects the following 13 features in exact order:

Feature	Type	Description
bedrooms	Float / Int	Number of bedrooms
bathrooms	Float	Number of bathrooms (supports increments like 1.5, 2.25)
sqft_living	Float / Int	Total interior living area in square feet
sqft_lot	Float / Int	Total lot size in square feet
floors	Float	Number of floors (levels) in the house
waterfront	Binary (0 or 1)	Whether the property overlooks a waterfront (0 = No, 1 = Yes)
view	Int (0–4)	Quality rating of the property's view
condition	Int (1–5)	Overall condition rating of the property
sqft_above	Float / Int	Square footage of interior space above ground level
sqft_basement	Float / Int	Square footage of the basement
yr_built	Int	Year the property was originally constructed
yr_renovated	Int	Year of last renovation (0 if never renovated)
city	Categorical (0–43)	Encoded city ID mapped automatically from the city dropdown


Supported Cities (CITY_MAPPING)

The application supports 44 cities mapped alphabetically from 0 to 43:
Click to view full City-to-ID mapping

City	ID	City	ID	City	ID
Algona	0	Inglewood-Finn Hill	15	Ravensdale	30
Auburn	1	Issaquah	16	Redmond	31
Beaux Arts Village	2	Kenmore	17	Renton	32
Bellevue	3	Kent	18	Sammamish	33
Black Diamond	4	Kirkland	19	SeaTac	34
Bothell	5	Lake Forest Park	20	Seattle	35
Burien	6	Maple Valley	21	Shoreline	36
Carnation	7	Medina	22	Skykomish	37
Clyde Hill	8	Mercer Island	23	Snoqualmie	38
Covington	9	Milton	24	Snoqualmie Pass	39
Des Moines	10	Newcastle	25	Tukwila	40
Duvall	11	Normandy Park	26	Vashon	41
Enumclaw	12	North Bend	27	Woodinville	42
Fall City	13	Pacific	28	Yarrow Point	43
Federal Way	14	Preston	29		
