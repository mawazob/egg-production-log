## Egg Production Log API

A simple REST API built with Flask for logging daily egg production per shed and getting a running total.

### Live demo

https://egg-production-log.onrender.com/

Hosted on Render's free plan, so the first load after a period of inactivity can take about a minute. Data is stored in memory and is cleared whenever the server restarts.

### Setup

1. Install Flask and Flask-CORS:

   ```
   pip install flask flask-cors
   ``````

2. Run the app:

   ```
   python app.py
   ```

The API runs at `http://127.0.0.1:5000`.
Open `http://127.0.0.1:5000/` in your browser to use the web page.

### Endpoints

#### POST /api/eggs

Logs a daily record.

Example body:

```json
{"shed": "Shed A", "date": "2026-12-14", "count": 120}
```

- `shed`, `date` and `count` are required.
- `shed` must be exactly `Shed A`, `Shed B` or `Shed C`. Any other name is rejected with status `400`.
- `count` must be a whole number, 0 or more.
- Returns the saved record with status `201`.
- Returns status `400` with an error message if something is missing or invalid.

#### GET /api/eggs

Returns all records, each with a `running_total`, plus the overall `total`.

Example response:

```json
{
  "records": [
    {"id": 1, "shed": "Shed A", "date": "2026-12-14", "count": 120, "running_total": 120},
    {"id": 2, "shed": "Shed B", "date": "2026-12-14", "count": 95, "running_total": 215}
  ],
  "total": 215
}
```

#### GET /api/eggs/summary

Returns total eggs per shed and per week. Weeks run from Monday to Sunday.

Example response:

```json
{
  "by_shed": {
    "Shed A": 330,
    "Shed B": 95
  },
  "by_week": {
    "14/12/2026 to 20/12/2026": 325,
    "21/12/2026 to 27/12/2026": 100
  }
}
```

### Web page

The page is `templates/index.html`. It has a form with a dropdown for the shed (Shed A, B or C), a date and an egg count. When you submit it, JavaScript (`fetch()`) sends a POST request to `/api/eggs`, then refreshes three tables without reloading the page: all records with running totals, totals per shed, and totals per week.

### Testing (PowerShell)

```powershell
Invoke-RestMethod -Uri http://127.0.0.1:5000/api/eggs -Method POST -ContentType "application/json" -Body '{"shed": "Shed A", "date": "2026-12-14", "count": 120}'

Invoke-RestMethod http://127.0.0.1:5000/api/eggs | ConvertTo-Json -Depth 5
```

### Notes

- Data is stored in an in-memory list, so all records are lost when the server restarts.
- Flask-CORS is enabled (`CORS(app)`), so the API can also be called from a page opened from a different origin, such as an HTML file opened directly from a folder. It is not needed when Flask serves the page itself.

### Possible uses

This API can be adapted for any small business that records a daily count per unit and wants weekly totals:

- Poultry and egg farms (eggs per shed)
- Dairy farms (litres of milk per cow)
- Fish farms (harvest per pond)
- Small bakeries and food producers (items made per day)
- Small workshops and tea or coffee growers

## By

***Brian Mawazo***