from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.dependencies import get_db
from src.main import app
from src.models import Base


def test_sales():
    engine = create_engine(
        "sqlite:///file:test_sales?mode=memory&cache=shared&uri=true",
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

    # /sales_report/ returns `total_revenue` and `total_discounts_given`
    response = client.get("/sales_report/")
    # report starts zeroed out
    assert response.json() == {
        "total_revenue": 0.0,
        "total_discounts_given": 0.0,
    }

    # /sell/ accepts optional `discount_percentage`
    response = client.get("/items/")
    bacon = [c for c in response.json() if c["name"] == "Bacon"][0]
    bacon_id = bacon["id"]

    response = client.post(
        "/sell/",
        json={"item_id": bacon_id, "quantity": 1, "discount_percentage": 10},
    )
    assert response.json() == {
        "message": "Sold 1 of Bacon",
        "remaining_stock": 19,
    }
    assert response.status_code == 200

    # `discount_percentage` must be between 0 and 100
    response = client.post(
        "/sell/",
        json={"item_id": bacon_id, "quantity": 1, "discount_percentage": -1},
    )
    assert (
        response.json()["detail"][0]["msg"]
        == "Input should be greater than or equal to 0"
    )
    assert response.status_code == 422

    response = client.post(
        "/sell/",
        json={"item_id": bacon_id, "quantity": 1, "discount_percentage": 101},
    )
    assert (
        response.json()["detail"][0]["msg"]
        == "Input should be less than or equal to 100"
    )
    assert response.status_code == 422

    # /sales_report/ returns values
    response = client.get("/sales_report/")
    # report starts zeroed out
    assert response.json() == {
        "total_revenue": 0.99,
        "total_discounts_given": 0.1,
    }
