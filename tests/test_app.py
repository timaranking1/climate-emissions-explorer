import pytest

from app import create_app
from extensions import db
from models import Country, EmissionRecord


@pytest.fixture()
def app(tmp_path):
    test_database = tmp_path / "test_emissions.db"

    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{test_database}",
    })

    with app.app_context():
        db.create_all()

        nigeria = Country(name="Nigeria", iso_code="NGA")
        ghana = Country(name="Ghana", iso_code="GHA")

        db.session.add_all([nigeria, ghana])
        db.session.commit()

        nigeria_record = EmissionRecord(
            country_id=nigeria.id,
            year=2020,
            co2=120.5,
            co2_per_capita=0.6,
            population=206000000,
            gdp=432000000000
        )

        ghana_record = EmissionRecord(
            country_id=ghana.id,
            year=2020,
            co2=25.3,
            co2_per_capita=0.8,
            population=31000000,
            gdp=70000000000
        )

        db.session.add_all([nigeria_record, ghana_record])
        db.session.commit()

        yield app

        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


def test_home_page_loads(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Climate Emissions Explorer" in response.data


def test_countries_page_loads(client):
    response = client.get("/countries")

    assert response.status_code == 200
    assert b"Nigeria" in response.data
    assert b"Ghana" in response.data


def test_country_detail_page_loads(client):
    response = client.get("/country/1")

    assert response.status_code == 200
    assert b"Nigeria" in response.data
    assert b"2020" in response.data


def test_compare_page_loads(client):
    response = client.get("/compare")

    assert response.status_code == 200
    assert b"Compare Countries" in response.data


def test_compare_results_show(client):
    response = client.get("/compare?country1=1&country2=2&year=2020")

    assert response.status_code == 200
    assert b"Nigeria" in response.data
    assert b"Ghana" in response.data
    assert b"CO" in response.data


def test_404_page(client):
    response = client.get("/this-page-does-not-exist")

    assert response.status_code == 404
    assert b"Page Not Found" in response.data

def test_nonexistent_country(client):
    response = client.get("/country/999")

    assert response.status_code == 404
    assert b"Page Not Found" in response.data

def test_invalid_country_id(client):
    response = client.get("/country/abc")

    assert response.status_code == 404
    assert b"Page Not Found" in response.data

def test_search_input_too_long(client):
    long_search = "a" * 101

    response = client.get("/countries", query_string={
        "search": long_search
    })

    assert response.status_code == 400       

def test_search_input_at_limit(client):
    limit_search = "a" * 100

    response = client.get("/countries", query_string={
        "search": limit_search
    })

    assert response.status_code == 200

def test_search_escapes_html(client):
    search_input = "<b>Hello</b>"

    response = client.get("/countries", query_string={
        "search": search_input
    })

    assert response.status_code == 200
    assert b"&lt;b&gt;Hello&lt;/b&gt;" in response.data
    assert b"<b>Hello</b>" not in response.data        

def test_clickjacking_protection(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.headers.get("X-Frame-Options") == "DENY"    

def test_mime_type_sniffing_protection(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.headers.get("X-Content-Type-Options") == "nosniff"  

def test_content_security_policy(client):
    response = client.get("/")

    assert response.status_code == 200

    csp = response.headers.get("Content-Security-Policy")

    assert csp is not None
    assert "default-src 'self'" in csp
    assert "object-src 'none'" in csp
    assert "frame-ancestors 'none'" in csp


def test_dashboard_uses_shared_year(client, app):
    with app.app_context():
        db.session.add(EmissionRecord(country_id=1, year=2021, co2=42))
        db.session.commit()
    page = client.get("/").get_data(as_text=True)
    assert "2020–2021" in page
    assert "<small>2020</small>" in page
    assert "206,000,000" in page and "120.50" in page
    assert "country1=1&amp;country2=2&amp;year=2020" in page


def test_dashboard_missing_pair(client, app):
    with app.app_context():
        EmissionRecord.query.filter_by(country_id=2).delete()
        db.session.commit()
    assert b"No shared year" in client.get("/").data


def test_dashboard_empty(client, app):
    with app.app_context():
        EmissionRecord.query.delete()
        db.session.commit()
    page = client.get("/")
    assert page.status_code == 200
    assert b"None" not in page.data


def test_comparison_distinguishes_zero_and_missing(client, app):
    with app.app_context():
        record = EmissionRecord.query.filter_by(country_id=1).one()
        record.gdp = None
        record.co2_per_capita = 0
        db.session.commit()
    page = client.get("/compare?country1=1&country2=2&year=2020").data
    assert b"Unavailable" in page and b">0.00<" in page
    assert b"95.20 Mt" in page
