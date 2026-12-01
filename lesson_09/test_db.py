import pytest
from sqlalchemy import create_engine, text

DB_CONNECTION_STRING = (
    "postgresql+psycopg2://postgres:Q185215053@localhost:5432/QA"
)

TEST_USER_IDS = {
    "add": 999901,
    "update": 999902,
    "delete": 999903,
}


@pytest.fixture(scope="module")
def db():
    """Подключение к базе данных для всех тестов модуля."""
    engine = create_engine(DB_CONNECTION_STRING)
    with engine.connect() as conn:
        yield conn


def _cleanup_student(db, user_id):
    """Удаляет тестовую запись студента по user_id."""
    db.execute(
        text("DELETE FROM student WHERE user_id = :uid"),
        {"uid": user_id},
    )
    db.commit()


def _insert_student(db, user_id, level):
    """Добавляет тестовую запись студента."""
    db.execute(
        text(
            "INSERT INTO student (user_id, level, education_form) "
            "VALUES (:uid, :level, :form)"
        ),
        {"uid": user_id, "level": level, "form": "тестовая"},
    )
    db.commit()


def test_add_student(db):
    """Добавление студента: запись появляется в таблице."""
    user_id = TEST_USER_IDS["add"]
    level = "test_level_add"

    _cleanup_student(db, user_id)
    _insert_student(db, user_id, level)

    count = db.execute(
        text(
            "SELECT COUNT(*) FROM student "
            "WHERE user_id = :uid AND level = :level"
        ),
        {"uid": user_id, "level": level},
    ).scalar()

    assert count == 1
    _cleanup_student(db, user_id)


def test_update_student(db):
    """Изменение студента: уровень меняется на новое значение."""
    user_id = TEST_USER_IDS["update"]
    old_level = "test_level_old"
    new_level = "test_level_new"

    _cleanup_student(db, user_id)
    _insert_student(db, user_id, old_level)

    db.execute(
        text("UPDATE student SET level = :new_level WHERE user_id = :uid"),
        {"new_level": new_level, "uid": user_id},
    )
    db.commit()

    level = db.execute(
        text("SELECT level FROM student WHERE user_id = :uid"),
        {"uid": user_id},
    ).scalar()

    assert level == new_level
    _cleanup_student(db, user_id)


def test_delete_student(db):
    """Удаление студента: после удаления записи в таблице нет."""
    user_id = TEST_USER_IDS["delete"]

    _cleanup_student(db, user_id)
    _insert_student(db, user_id, "test_level_del")

    _cleanup_student(db, user_id)

    count = db.execute(
        text("SELECT COUNT(*) FROM student WHERE user_id = :uid"),
        {"uid": user_id},
    ).scalar()

    assert count == 0
