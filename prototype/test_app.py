import sqlite3
from pathlib import Path

import pytest

from app import app
from area_filter import filter_incidents
from crime_frequency import analyze_frequency


@pytest.fixture
def client(tmp_path, monkeypatch):
    database = tmp_path / "test-crime.db"
    schema = Path(__file__).with_name("schema.sql").read_text(
        encoding="utf-8"
    )

    with sqlite3.connect(database) as connection:
        connection.executescript(schema)
        connection.executemany(
            """
            INSERT INTO incidents (
                id, source, source_record_id, record_kind,
                crime_type, description, location,
                incident_date, incident_time, timezone,
                latitude, longitude, location_precision
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    2, "test_source", "002", "call_for_service",
                    "theft", "Test theft report", "200 BLK TEST ST",
                    "2026-11-02", "14:30:00", None,
                    33.65, -117.92, "block",
                ),
                (
                    1, "test_source", "001", "call_for_service",
                    "burglary", "Test burglary report", "100 BLK TEST ST",
                    "2026-11-01", "09:00:00", None,
                    33.64, -117.91, "block",
                ),
                (
                    3, "test_source", "003", "call_for_service",
                    "other", "Report without coordinates", None,
                    None, None, None,
                    None, None, "unknown",
                ),
            ],
        )

    monkeypatch.setitem(app.config, "TESTING", True)
    monkeypatch.setitem(app.config, "DATABASE", str(database))

    with app.test_client() as test_client:
        yield test_client


def test_map_route_serves_expected_page(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.mimetype == "text/html"

    html = response.get_data(as_text=True)
    assert "<title>Crime Busters</title>" in html
    assert 'id="map"' in html
    assert 'id="crime-type-filter"' in html
    assert "leaflet.js" in html
    assert 'id="area-form"' in html
    assert 'id="area-table"' in html
    assert "Analyze around map center" in html


def test_area_summary_uses_the_same_records_as_the_map(client):
    # Two calls share a point. Keep the record without a category in the total.
    with sqlite3.connect(app.config["DATABASE"]) as connection:
        connection.execute("UPDATE incidents SET city = 'City A' WHERE id = 1")
        connection.execute("""INSERT INTO incidents
            (source, source_record_id, record_kind, city, latitude, longitude, location_precision)
            VALUES ('test_source', '004', 'call_for_service', 'City B', 33.64, -117.91, 'block')""")
    params = {"lat": 33.64, "lon": -117.91, "radius_miles": 0}

    def summary(**filters):
        response = client.get("/api/map-incidents", query_string={**params, **filters})
        assert response.status_code == 200
        result = response.get_json()
        assert result["total_incidents"] == len(result["incidents"])
        return ([row["source_record_id"] for row in result["incidents"]],
                result["by_crime_type"])

    assert summary() == (["001", "004"], {"burglary": 1})
    assert summary(radius_miles=2) == (["001", "002", "004"], {"burglary": 1, "theft": 1})
    assert summary(city="City B", crime_type="unclassified") == (["004"], {})
    assert summary(city="City A", crime_type="unclassified") == ([], {})


@pytest.mark.parametrize("params", [
    {"lat": "33.64", "radius_miles": "1"},
    {"lat": "91", "lon": "0", "radius_miles": "1"},
    {"lat": "0", "lon": "0", "radius_miles": "-1"},
    {"lat": "0", "lon": "0", "radius_miles": "nan"},
])
def test_invalid_area_is_a_client_error(client, params):
    response = client.get("/api/map-incidents", query_string=params)
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_incidents_route_returns_expected_records(client):
    response = client.get("/api/incidents")

    assert response.status_code == 200
    assert response.is_json
    assert response.get_json() == {
        "count": 2,
        "incidents": [
            {
                "id": 1,
                "source": "test_source",
                "source_record_id": "001",
                "record_kind": "call_for_service",
                "crime_type": "burglary",
                "description": "Test burglary report",
                "location": "100 BLK TEST ST",
                "incident_date": "2026-11-01",
                "incident_time": "09:00:00",
                "timezone": None,
                "latitude": 33.64,
                "longitude": -117.91,
                "location_precision": "block",
            },
            {
                "id": 2,
                "source": "test_source",
                "source_record_id": "002",
                "record_kind": "call_for_service",
                "crime_type": "theft",
                "description": "Test theft report",
                "location": "200 BLK TEST ST",
                "incident_date": "2026-11-02",
                "incident_time": "14:30:00",
                "timezone": None,
                "latitude": 33.65,
                "longitude": -117.92,
                "location_precision": "block",
            },
        ],
    }


def test_incidents_route_returns_empty_list_for_empty_database(client):
    with sqlite3.connect(app.config["DATABASE"]) as connection:
        connection.execute("DELETE FROM incidents")

    response = client.get("/api/incidents")

    assert response.status_code == 200
    assert response.get_json() == {"count": 0, "incidents": []}


def test_incidents_route_handles_missing_database(
    client, tmp_path, monkeypatch
):
    missing_database = tmp_path / "missing.db"
    monkeypatch.setitem(app.config, "DATABASE", str(missing_database))

    response = client.get("/api/incidents")

    assert response.status_code == 503
    assert response.get_json() == {
        "error": "Incident database unavailable"
    }
    assert not missing_database.exists()


def test_frequency_for_selected_sqlite_incidents(client):
    response = client.get("/api/incidents")
    assert response.status_code == 200
    records = response.get_json()["incidents"]
    selected = filter_incidents(records, 33.64, -117.91, 0)

    assert [row["source_record_id"] for row in selected] == ["001"]
    assert analyze_frequency(selected) == {
        "total_incidents": 1,
        "by_crime_type": {"burglary": 1},
        "by_date": {"2026-11-01": 1},
        "by_hour": {"09:00": 1},
    }

@pytest.fixture
def chart_states(client, tmp_path):
    import json
    from html.parser import HTMLParser
    import os
    import shutil
    import subprocess

    chrome = (shutil.which("google-chrome") or shutil.which("chromium")
              or shutil.which("chromium-browser"))
    mac_chrome = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    if not chrome and mac_chrome.is_file():
        chrome = str(mac_chrome)
    if not chrome:
        if os.environ.get("GITHUB_ACTIONS"):
            pytest.fail("Chart regression requires Chrome on the CI runner")
        pytest.skip("Chrome or Chromium is required for the browser regression")

    # A second record at the center shares a marker and has no category.
    with sqlite3.connect(app.config["DATABASE"]) as connection:
        connection.execute("""INSERT INTO incidents
            (source, source_record_id, record_kind, latitude, longitude, location_precision)
            VALUES ('test_source', '004', 'call_for_service', 33.64, -117.91, 'block')""")

    endpoint = "/api/map-incidents"
    responses = {endpoint: client.get(endpoint).get_json()}
    for radius, category in [(0, None), (2, None), (2, "theft"), (0, "theft")]:
        url = f"{endpoint}?lat=33.64&lon=-117.91&radius_miles={radius}"
        if category:
            url += f"&crime_type={category}"
        response = client.get(url)
        assert response.status_code == 200
        responses[url] = response.get_json()

    page = client.get("/").get_data(as_text=True)
    fixture = Path(__file__).parent / "tests" / "chart_browser.js"
    script = fixture.read_text(encoding="utf-8")
    # Only tile rendering and HTTP transport are replaced. Chrome executes
    # the Flask page's own form, event handlers and chart on real DOM nodes.
    page = page.replace('<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">', "")
    page = page.replace('<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>',
                        f"<script>const responses = {json.dumps(responses)};</script><script>{script}</script>")
    path = tmp_path / "chart.html"
    path.write_text(page, encoding="utf-8")
    run = subprocess.run(
        [chrome, "--headless", "--no-sandbox", "--disable-gpu",
         "--disable-dev-shm-usage", f"--user-data-dir={tmp_path / 'profile'}",
         "--dump-dom", "--virtual-time-budget=3000", path.as_uri()],
        capture_output=True, text=True, timeout=45, check=True,
    )
    class ResultParser(HTMLParser):
        states = None

        def handle_starttag(self, tag, attrs):
            if tag == "body":
                encoded = dict(attrs).get("data-chart-results")
                if encoded:
                    self.states = json.loads(encoded)

    result = ResultParser()
    result.feed(run.stdout)
    assert result.states is not None, run.stdout[-1800:]
    return result.states


def test_type_chart_renders_counts_and_full_scale(chart_states):
    assert chart_states["at_center"] == [
        ["burglary", 1, 1, 2], ["Unclassified", 1, 1, 2]
    ]


def test_chart_includes_only_records_within_selected_radius(chart_states):
    assert chart_states["wider"] == [
        ["burglary", 1, 1, 3], ["theft", 1, 1, 3], ["Unclassified", 1, 1, 3]
    ]
    assert chart_states["empty"] == {"hidden": True, "bars": 0}


def test_chart_updates_when_filter_changes_or_area_is_cleared(chart_states):
    assert chart_states["filtered"] == [["theft", 1, 1, 1]]
    assert chart_states["restored"] == [["theft", 1, 1, 1]]
    assert chart_states["cleared"] is True
