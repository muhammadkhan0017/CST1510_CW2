
import sqlite3
import pytest

from app_model.records import (
    add_record,
    get_all_records,
    search_records,
    update_record,
    delete_record
)


@pytest.fixture
def conn():
    connection = sqlite3.connect(":memory:")
    connection.execute("""
        CREATE TABLE records (
            country TEXT,
            continent TEXT,
            cases INTEGER,
            deaths INTEGER,
            recovered INTEGER,
            tests INTEGER,
            population INTEGER,
            active INTEGER
        )
    """)
    yield connection
    connection.close()


def test_add_record(conn):
    add_record(conn, {
        "country": "Test Country",
        "continent": "Europe",
        "cases": 100,
        "deaths": 5
    })
    assert len(get_all_records(conn)) == 1


def test_update_record(conn):
    add_record(conn, {
        "country": "Test Country",
        "continent": "Europe",
        "cases": 100
    })
    result = update_record(conn, 1, "cases", 200)
    assert result is True
    assert get_all_records(conn).iloc[0]["cases"] == 200


def test_delete_record(conn):
    add_record(conn, {
        "country": "Test Country",
        "continent": "Europe",
        "cases": 100
    })
    result = delete_record(conn, 1)
    assert result is True
    assert len(get_all_records(conn)) == 0


def test_search_records(conn):
    add_record(conn, {
        "country": "Ireland",
        "continent": "Europe",
        "cases": 100
    })
    result = search_records(conn, "country", "Ireland")
    assert len(result) == 1
