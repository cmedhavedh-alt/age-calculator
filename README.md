# Age Calculator: Birthday Explorer

#### Video Demo: [Watch Video Demo](https://youtu.be/K4UmxM1e0oY)

#### Description:

Age Calculator: Birthday Explorer is a bilingual web application that allows users to explore their age and birthday in detail. Instead of simply calculating age in years, the application provides several interesting statistics and personal insights based on a person’s date of birth.

Users can calculate their age in years, months, and days, as well as see their total age in months, weeks, days, hours, minutes, and seconds. The application also displays the weekday of birth, zodiac sign, Hijri birth date and Hijri age, countdown to the next birthday, important life milestones, and a famous person and historical event associated with the same birthday. It also includes an age comparison feature that allows users to compare two people’s ages.

The application supports both Arabic and English, with appropriate language switching and date formatting. It is designed to be simple and accessible, and it does not require user accounts or store personal birth dates.

## Files

* **app.py**: The main Flask application. It handles the application routes, receives and validates user input, calculates age statistics, determines the next birthday, calculates life milestones, retrieves birthday information from the database, and handles age comparisons and language selection. Claude helped me understand and improve parts of the application and fix specific bugs in this file, and I tested the fixes myself.
* **translations.py**: Contains the Arabic and English translations used throughout the application, including interface text, weekdays, months, Hijri information, zodiac signs, milestones, and measurement units.
* **events.csv**: Contains famous births and historical events associated with calendar dates, with the year and descriptions in Arabic and English. Google AI Mode helped generate the initial monthly data, which I manually reviewed, verified, corrected, and combined into the final dataset.
* **import_events.p**y: Reads the events.csv file and imports its data into the SQLite database. It creates the required database table and an index to make birthday searches more efficient.
* **events.db**: The SQLite database containing the famous births and historical events imported from events.csv.
* **templates/layout.html**: The base HTML template shared by the application’s pages.
* **templates/index.html**: The main page where users enter their birth date and access the application’s features.
* **templates/result.html**: Displays the calculated age, birthday information, Hijri date, zodiac sign, next birthday countdown, life milestones, and matching historical information. Claude helped fix specific bugs in this file, and I tested the fixes myself.
* **templates/compare.html**: Displays the results of comparing the ages of two people.
* **static/styles.css**: Contains the CSS styles used to control the application’s appearance, layout, and responsive design.
* **requirements.txt**: Lists the Python libraries required to run the application, including Flask, cs50, hijridate, and python-dateutil.

## Design Decisions

SQLite instead of using the CSV file directly: I chose SQLite to store the birthday information because it provides a structured way to organize and retrieve data. The CSV file is used as the source dataset, while the database makes searching by month and day more convenient.

One record per birth or event: Each famous birth and historical event is stored as a separate record. This makes the data easier to manage and allows the application to retrieve different types of information independently.

Random selection of birthday information: When multiple famous births or historical events share the same date, the application selects an entry to display, making the results more varied.

Separate translation file: I placed the Arabic and English translations in translations.py instead of writing them directly in the HTML templates. This keeps the application more organized and makes translations easier to maintain.

Date calculations: I used Python’s date and dateutil libraries to calculate age accurately in years, months, and days, and to handle birthday calculations and leap years.

Hijri calendar: I used the hijridate library to convert Gregorian dates into Hijri dates and calculate Hijri age.

Input validation and security: The application validates submitted dates, rejects future dates and invalid input, uses parameterized SQL queries, and relies on Jinja’s automatic escaping when displaying user-provided data.

Language and date formatting: The application supports Arabic and English and adjusts the displayed text and date information according to the selected language.

Theme selection: I added a light and dark mode toggle in templates/layout.html, with CSS variables in static/styles.css. The selected theme is saved in the browser's local storage and remains active when the page is reloaded.

## Data and Challenges

I used Google AI Mode to generate the raw data, one month at a time: two famous births and two historical events for each day. I did not trust its output as it was. After each month, I checked every entry myself by searching Google and Wikipedia, verifying the year, the name, and the description, and I corrected or replaced the entries that were wrong. I paid special attention to disputed dates and to dates given in the Julian calendar. Only after all months were reviewed did I ask Google AI Mode to merge them into one CSV file. I then sent the merged file to Claude and ChatGPT to look for factual errors and duplicates; I treated their answers as hints and checked anything they flagged myself before changing it.

One of the main challenges was ensuring accurate date calculations, especially when dealing with leap years, different calendar systems, and birthdays that occur on February 29. Another challenge was supporting Arabic and English while maintaining consistent translations and a suitable layout for both languages. I also had to test the different features carefully to make sure that the results were correct and that invalid input was handled properly.

Some time-based milestones are approximate. For example, the billionth-second milestone is calculated using whole days, so its displayed date may differ from the exact moment by several hours. Hour, minute, and second calculations use the server’s time zone, which may differ from the user’s local time.

The application currently uses a development secret key and has debug mode enabled. Before deploying it publicly, the secret key must be replaced with a secure value and debug mode must be disabled.

## Use of AI

Claude (Anthropic): Served as my primary AI assistant throughout the entire project, from the initial idea to the final submission preparation. I first presented my idea to Claude and discussed it with it until we developed the project concept. Claude then provided me with a step-by-step roadmap covering the entire development process, from setting up the project and creating its files to implementing its features, testing the application, and preparing it for submission. Throughout development, whenever I encountered a programming concept or a problem I did not understand, I asked Claude to explain it in detail. When I wrote code but was unsure whether it was correct or could be improved, I shared it with Claude, which reviewed it, suggested improvements, and discussed the alternatives with me. It also helped me troubleshoot problems, review my implementation, and fix specific bugs in app.py and result.html. I tested the fixes and checked the application’s functionality myself. Claude was my main learning and development assistant, helping me understand the work and make progress throughout the project.

Google AI Mode: Generated the raw data for events.csv and merged the monthly files. I verified every entry myself.

ChatGPT (OpenAI): Used to discuss the idea, suggest features, research similar websites, and, together with Claude, to double-check the merged data file.

I used these AI tools as assistants during research, planning, learning, and development. I remained responsible for the project’s direction, decisions, data verification, testing, and understanding of the final implementation.

## How to Run

1. Install the required dependencies:

pip install -r requirements.txt

2. Create and populate the database:

python import_events.py

3. Start the Flask development server:

flask --app app run

4. Open the application in your browser at:
    http://127.0.0.1:5000

## Future Work

* Add more famous births and historical events to expand the birthday database.
* Allow users to generate and share an image of their birthday results.
* Add more information about historical events associated with Hijri dates.
* Deploy the application publicly so that anyone can access it online.
