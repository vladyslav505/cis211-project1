# CIS 211 Project 1: Learning Portfolio

A three-page Streamlit portfolio with coursework examples and a fictional campus event budget calculator.

## Pages
- Home: introduction, skills and profile
- Coursework: Lab 4 and Lab 5
- Event Planner: event estimates, budget status, cost table and optional chart

## Run
python -m pip install -r requirements.txt

python -m streamlit run app.py

## Test
python -m unittest -v test_planner.py

## Notes
Prices are fictional. This app does not process payments, book events or store visitor records.

The calculation and planner interface adapt the supplied teaching candidates. ChatGPT provided additional implementation guidance.
