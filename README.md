# REST API Series — Web Scraper

A versatile Flask-based REST API that scrapes website content, returns structured JSON, and auto-saves results as files.

---

## ​ Overview

This project leverages Flask, Requests, and BeautifulSoup to create a scalable, modular REST API for scraping web pages. It includes:

- Dynamic URL scraping (`POST /scrape`)
- Configurable default URL scraping (`GET /scrape/to_json`)
- Automatic JSON saving in the project root
- Structured routing using Flask Blueprints
- Utility functions for parsing (e.g., extracting chapter titles from UrduPoint)

---

## ​ Features

- **Dynamic Scraping**: Send any URL via JSON, and get the HTML response structured as JSON.
- **Auto-save**: Scraped results are saved as `.json` files in project root with timestamped filenames.
- **Blueprint Architecture**: Clean codebase using Flask’s app factory and blueprints for modularity.
- **Env Configuration**: Set a default scraped URL using `.env` (`TARGET_URL`).
- **Extendable**: Easily add more scraping logic or endpoints as needed.

---

---

##  Setup Instructions

1. Clone the repository:

    ```bash
    git clone https://github.com/mudassirejaz-art/restapi-series.git
    cd restapi-series
    ```

2. Activate virtual environment:

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3. Install dependencies:

    ```bash
    pip install -r requirements.txt
    ```

4. Create a `.env` file with:

    ```
    TARGET_URL=https://www.urdupoint.com/islam/hadees-books/sunan-abi-dawud.html
    ```

---

##  API Endpoints & Usage

| Endpoint                   | Method | Description                                                     |
|----------------------------|--------|-----------------------------------------------------------------|
| `/scrape`                 | POST   | Scrape any URL passed in request JSON (body)                    |
| `/scrape/to_json`         | GET    | Scrape default `TARGET_URL` from `.env`                         |
| `/scrape/to_json?save=1`  | GET    | Scrape and **save** result as JSON file                         |
| `/scrape/chapters`        | GET    | Scrape chapters and links from the default `TARGET_URL`         |

---

## Contributing
Contributions are encouraged! Feel free to submit issues or pull requests.

## License
Distributed under the MIT License. Check the **LICENSE** file for details.


---

###  Readability & Quality Notes:
- Sections follow standard best practices: Overview, Features, Setup, Usage, Architecture, Contribution, License.  
:contentReference[oaicite:1]{index=1}  
- Blueprint pattern highlighted for clarity and professional structure.  
:contentReference[oaicite:2]{index=2}  
- README kept concise, well-formatted, and helpful for users or developers.


