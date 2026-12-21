"""A small practice web API for the Web Development notebooks, built from data/practice_data.csv.

You don't need to read this file to do the notebooks: they treat it like any API on the internet.
(After notebook 03 you'll be able to read it, and you'll recognise everything in it.)

    from practice_api import start_practice_api
    base_url = start_practice_api()        # e.g. "http://127.0.0.1:53817"

Endpoints:
    GET  /health
    GET  /pitchers?team=NYY&page=1&per_page=50          (paginated)
    GET  /pitchers/{pitcher_id}
    GET  /pitchers/{pitcher_id}/pitches?date=2026-08-20&limit=100
    GET  /games?date=2026-08-20
    GET  /secure/me                                       (needs the header  Authorization: Bearer <token>)
    GET  /flaky?key=anything                              (fails twice, then works)
    GET  /slow?seconds=2
    POST /notes      JSON body: {"pitcher_id": 123, "text": "..."}
    GET  /notes?pitcher_id=123
"""
import math
import socket
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import uvicorn
from fastapi import FastAPI, Header, HTTPException, Query, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

PRACTICE_TOKEN = "practice-token-123"

# ---------------------------------------------------------------------------
# Running FastAPI apps in the background of a notebook
# ---------------------------------------------------------------------------
_servers = {}


def _free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def start_server(app, name="default"):
    """Start a web app on a free port on your own computer, in the background, and return its base URL.
    Starting another app with the same name stops the earlier one first. Only your computer can reach it."""
    stop_server(name)
    port = _free_port()
    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning"))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    deadline = time.time() + 15
    while not server.started:
        if not thread.is_alive() or time.time() > deadline:
            raise RuntimeError("The server didn't start: look for an error message above")
        time.sleep(0.02)
    _servers[name] = (server, thread)
    return f"http://127.0.0.1:{port}"


def stop_server(name="default"):
    """Stop a server started with start_server (does nothing if it isn't running)."""
    server, thread = _servers.pop(name, (None, None))
    if server is not None:
        server.should_exit = True
        thread.join(timeout=5)


# ---------------------------------------------------------------------------
# The practice API
# ---------------------------------------------------------------------------
def _find_data_file(name="practice_data.csv"):
    for folder in [Path(__file__).resolve().parent, *Path(__file__).resolve().parents, Path.cwd(), *Path.cwd().parents]:
        if (folder / "data" / name).exists():
            return folder / "data" / name
    raise FileNotFoundError(f"Could not find data/{name}")


def _clean(value):
    """Turn pandas/NumPy values into plain JSON-friendly Python values (NaN becomes None)."""
    if value is None:
        return None
    if hasattr(value, "item"):
        value = value.item()
    if isinstance(value, float) and math.isnan(value):
        return None
    return value


class NoteIn(BaseModel):
    pitcher_id: int
    text: str = Field(min_length=1, max_length=280)


def create_practice_app():
    columns = ["game_pk", "game_date", "inning", "inning_topbot", "home_team", "away_team", "player_name",
               "pitcher", "p_throws", "pitch_type", "release_speed", "plate_x", "plate_z", "description", "events"]
    pitches = pd.read_csv(_find_data_file(), usecols=columns)
    pitches["team"] = pitches["home_team"].where(pitches["inning_topbot"] == "Top", pitches["away_team"])
    info = (pitches.groupby("pitcher")
            .agg(name=("player_name", "first"), throws=("p_throws", "first"),
                 team=("team", lambda s: s.mode().iloc[0]), pitches=("pitch_type", "size"))
            .sort_values(["team", "name"]))
    games = (pitches.groupby("game_pk")
             .agg(date=("game_date", "first"), home_team=("home_team", "first"),
                  away_team=("away_team", "first"), pitches=("pitch_type", "size"))
             .reset_index().sort_values(["date", "game_pk"]))

    app = FastAPI(title="Practice Pitch API", version="1.0")
    app.state.notes = []
    app.state.flaky_calls = {}

    def pitcher_summary(pitcher_id):
        row = info.loc[pitcher_id]
        return {"id": int(pitcher_id), "name": row["name"], "throws": row["throws"], "team": row["team"]}

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/pitchers")
    def list_pitchers(request: Request, team: str | None = None,
                      page: int = Query(1, ge=1), per_page: int = Query(50, ge=1, le=100)):
        selected = info if team is None else info[info["team"] == team.upper()]
        total = len(selected)
        pages = max(1, math.ceil(total / per_page))
        chunk = selected.iloc[(page - 1) * per_page: page * per_page]
        next_url = None
        if page < pages:
            query = f"page={page + 1}&per_page={per_page}" + (f"&team={team}" if team else "")
            next_url = f"/pitchers?{query}"
        return {"page": page, "per_page": per_page, "total": total, "pages": pages, "next": next_url,
                "results": [pitcher_summary(pid) for pid in chunk.index]}

    @app.get("/pitchers/{pitcher_id}")
    def get_pitcher(pitcher_id: int):
        if pitcher_id not in info.index:
            raise HTTPException(status_code=404, detail=f"Pitcher {pitcher_id} not found")
        mine = pitches[pitches["pitcher"] == pitcher_id]
        mix = mine["pitch_type"].value_counts(normalize=True).round(3)
        fastest = mine.loc[mine["release_speed"].idxmax()]
        return {**pitcher_summary(pitcher_id), "pitches": int(len(mine)),
                "pitch_mix": {k: float(v) for k, v in mix.items()},
                "fastest": {"speed": _clean(fastest["release_speed"]), "date": fastest["game_date"]}}

    @app.get("/pitchers/{pitcher_id}/pitches")
    def pitcher_pitches(pitcher_id: int, date: str | None = None, limit: int = Query(100, ge=1, le=1000)):
        if pitcher_id not in info.index:
            raise HTTPException(status_code=404, detail=f"Pitcher {pitcher_id} not found")
        mine = pitches[pitches["pitcher"] == pitcher_id]
        if date is not None:
            mine = mine[mine["game_date"] == date]
        return [
            {"game_pk": int(r.game_pk), "date": r.game_date, "inning": int(r.inning),
             "pitch_type": _clean(r.pitch_type), "speed": _clean(r.release_speed),
             "location": {"x": _clean(r.plate_x), "z": _clean(r.plate_z)},
             "result": {"description": r.description, "event": _clean(r.events)}}
            for r in mine.head(limit).itertuples()
        ]

    @app.get("/games")
    def list_games(date: str | None = None):
        selected = games if date is None else games[games["date"] == date]
        return [{key: _clean(value) for key, value in row.items()} for row in selected.to_dict(orient="records")]

    @app.get("/secure/me")
    def secure_me(authorization: str | None = Header(default=None)):
        if authorization is None:
            raise HTTPException(status_code=401, detail="Missing Authorization header",
                                headers={"WWW-Authenticate": "Bearer"})
        if authorization != f"Bearer {PRACTICE_TOKEN}":
            raise HTTPException(status_code=403, detail="Invalid token")
        return {"user": "practice-student", "plan": "free", "requests_left_today": 999}

    @app.get("/flaky")
    def flaky(key: str = "default"):
        calls = app.state.flaky_calls.get(key, 0) + 1
        app.state.flaky_calls[key] = calls
        if calls == 1:
            return JSONResponse({"detail": "Service temporarily unavailable"}, status_code=503)
        if calls == 2:
            return JSONResponse({"detail": "Too many requests"}, status_code=429, headers={"Retry-After": "1"})
        return {"key": key, "attempts": calls, "data": [1, 2, 3]}

    @app.get("/slow")
    def slow(seconds: float = Query(1.0, ge=0, le=10)):
        time.sleep(seconds)
        return {"slept": seconds}

    @app.post("/notes", status_code=201)
    def add_note(note: NoteIn):
        if note.pitcher_id not in info.index:
            raise HTTPException(status_code=404, detail=f"Pitcher {note.pitcher_id} not found")
        saved = {"id": len(app.state.notes) + 1, "pitcher_id": note.pitcher_id, "text": note.text,
                 "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        app.state.notes.append(saved)
        return saved

    @app.get("/notes")
    def list_notes(pitcher_id: int | None = None):
        return [n for n in app.state.notes if pitcher_id is None or n["pitcher_id"] == pitcher_id]

    return app


def start_practice_api():
    """Start the practice API in the background (restarting it if it's already running). Returns its base URL."""
    return start_server(create_practice_app(), name="practice_api")
