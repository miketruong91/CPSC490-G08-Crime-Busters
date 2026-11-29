"""Summarize selected crime incidents by type, date, and hour (Issue #18).

Input is the iterable of records already selected by area_filter.filter_incidents.
Missing/invalid category and timestamp values are not included in their group
counts. The overall incident count still includes every selected record.

Standardized rows use incident_date and incident_time from the map API.
"""
from collections import Counter
from datetime import date, datetime, time


def _iso_date(value):
    if isinstance(value, datetime):
        value = value.date()
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, str):
        try:
            return date.fromisoformat(value.strip()).isoformat()
        except ValueError:
            pass
    return None


def _hour_bucket(value):
    if isinstance(value, str):
        try:
            value = time.fromisoformat(value.strip())
        except ValueError:
            return None
    if isinstance(value, time):
        return f"{value.hour:02d}:00"
    return None


def _date_and_hour(incident):
    """Return (ISO date, hour) or (None, None) for unavailable timestamps."""
    if "incident_date" in incident or "incident_time" in incident:
        return _iso_date(incident.get("incident_date")), _hour_bucket(incident.get("incident_time"))

    raw = incident.get("datetime")
    if raw is None:
        raw = incident.get("timestamp")
    if isinstance(raw, datetime):
        return raw.date().isoformat(), f"{raw.hour:02d}:00"
    if isinstance(raw, str):
        try:
            parsed = datetime.fromisoformat(raw.strip().replace("Z", "+00:00"))
            return parsed.date().isoformat(), f"{parsed.hour:02d}:00"
        except ValueError:
            pass

    day = _iso_date(incident.get("date"))
    if day is None:
        return None, None
    return day, _hour_bucket(incident.get("time"))


def analyze_frequency(incidents):
    """Return incident totals and frequency dictionaries for selected records.

    Grouped values are ordered alphabetically/chronologically for stable output.
    Dates use YYYY-MM-DD; hours use 24-hour HH:00 labels.
    """
    by_type, by_date, by_hour = Counter(), Counter(), Counter()
    total = 0
    for incident in incidents:
        total += 1
        crime_type = incident.get("crime_type")
        if isinstance(crime_type, str) and crime_type.strip():
            by_type[crime_type.strip()] += 1

        incident_date, incident_hour = _date_and_hour(incident)
        if incident_date is not None:
            by_date[incident_date] += 1
        if incident_hour is not None:
            by_hour[incident_hour] += 1

    return {
        "total_incidents": total,
        "by_crime_type": dict(sorted(by_type.items())),
        "by_date": dict(sorted(by_date.items())),
        "by_hour": dict(sorted(by_hour.items())),
    }
