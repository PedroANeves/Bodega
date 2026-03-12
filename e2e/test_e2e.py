from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import main
from main import app
from src.database import get_db
from src.models import Base, Item


def test_api():
    client = TestClient(app)
    response = client.get("/")

    assert response.json() == {"message": "Welcome to Bodega API"}
    assert response.status_code == 200


def test_depends():
    engine = create_engine(
        "sqlite:///file::memory:?cache=shared&uri=true",
        connect_args={"check_same_thread": False},
    )
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(
        autocommit=False, autoflush=False, bind=engine
    )

    def get_test_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = get_test_db

    client = TestClient(app)

    # start with no inventory
    response = client.get("/items/")

    assert response.json() == []
    assert response.status_code == 200


def test_main():
    engine = create_engine(
        "sqlite:///file::memory:?cache=shared&uri=true",
        connect_args={"check_same_thread": False},
    )
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(
        autocommit=False, autoflush=False, bind=engine
    )
    test_db_session = TestingSessionLocal()

    old_session = main.db_session
    main.db_session = test_db_session

    def get_test_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = get_test_db

    try:
        client = TestClient(app)

        # start with no inventory
        response = client.get("/items/")

        assert response.json() == []
        assert response.status_code == 200

        # populate items
        items = [
            {"name": "Apples", "price": 1.50, "quantity": 10},
            {"name": "Bacon", "price": 0.99, "quantity": 20},
            {"name": "Cookies", "price": 1.00, "quantity": 30},
        ]
        for item in items:
            response = client.post("/items/", json=item)

            assert response.json() | {"id": 1} == item | {"id": 1}
            assert response.status_code == 200

        # db is populated
        response = client.get("/items/")

        assert len(response.json()) == 3
        assert response.json() == [
            {
                "id": 1,
                "name": "Apples",
                "price": 1.5,
                "quantity": 10,
            },
            {
                "id": 2,
                "name": "Bacon",
                "price": 0.99,
                "quantity": 20,
            },
            {
                "id": 3,
                "name": "Cookies",
                "price": 1.0,
                "quantity": 30,
            },
        ]
        assert response.status_code == 200

        # can't add Apples twice
        response = client.post(
            "/items/", json={"name": "Apples", "price": 1.50, "quantity": 10}
        )
        assert response.json() == {"detail": "Item already exists"}
        assert response.status_code == 400

        # sell 5 cookies
        response = client.get("/items/")
        cookies = [c for c in response.json() if c["name"] == "Cookies"][0]
        cookies_id = cookies["id"]

        response = client.post(
            "/sell/", json={"item_id": cookies_id, "quantity": 5}
        )
        assert response.json() == {
            "message": "Sold 5 of Cookies",
            "remaining_stock": 25,
        }
        assert response.status_code == 200

        # can't sell non existent item
        response = client.post("/sell/", json={"item_id": 999, "quantity": 1})
        assert response.json() == {"detail": "Item not found"}
        assert response.status_code == 404

        # can't sell more than we have
        response = client.post(
            "/sell/", json={"item_id": cookies_id, "quantity": 100}
        )
        assert response.json() == {"error": "Not enough stock!"}
        assert response.status_code == 200

    finally:
        main.db_session = old_session
        test_db_session.close()
