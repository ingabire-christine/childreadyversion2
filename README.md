# ChildReady - Hello World

- Basic Flask web page deployed on the cloud (Render, free plan)
- Database: SQLite, one table called `messages`
- The table contains one record: `hello world`
- The web page connects to the database, retrieves the record,
  and displays it
- `/health` returns JSON proving the connection:
  status, database, table, record count and records

## Run locally (Windows, VS Code terminal)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Then open http://127.0.0.1:5000 and http://127.0.0.1:5000/health



