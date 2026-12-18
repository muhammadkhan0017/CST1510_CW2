
import pytest

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.users import register_user, login_user


@pytest.fixture
def conn():
    connection = connect_database(":memory:")
    create_user_table(connection)
    yield connection
    connection.close()


def test_register_new_user(conn):
    success, message = register_user(conn, "testuser", "Password123")
    assert success is True


def test_register_duplicate_user(conn):
    register_user(conn, "testuser", "Password123")
    success, message = register_user(conn, "testuser", "Password456")
    assert success is False


def test_register_empty_username(conn):
    success, message = register_user(conn, "", "Password123")
    assert success is False


def test_register_short_password(conn):
    success, message = register_user(conn, "testuser", "123")
    assert success is False


def test_login_correct_password(conn):
    register_user(conn, "testuser", "Password123")
    success, message = login_user(conn, "testuser", "Password123")
    assert success is True


def test_login_wrong_password(conn):
    register_user(conn, "testuser", "Password123")
    success, message = login_user(conn, "testuser", "WrongPassword")
    assert success is False


def test_login_unknown_user(conn):
    success, message = login_user(conn, "unknown", "Password123")
    assert success is False

def test_register_username_with_comma(conn):
    success, message = register_user(conn, "test,user", "Password123")
    assert success is False
