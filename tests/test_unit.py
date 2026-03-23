import pytest

from pydantic import ValidationError
from src.models import Apartment
from src.models import Tenant

def test_apartment_fields():
    data = Apartment(
        key="apart-test",
        name="Test Apartment",
        location="Test Location",
        area_m2=50.0,
        rooms={
            "room-1": {"name": "Living Room", "area_m2": 30.0},
            "room-2": {"name": "Bedroom", "area_m2": 20.0}
        }
    )
    assert data.key == "apart-test"
    assert data.name == "Test Apartment"
    assert data.location == "Test Location"
    assert data.area_m2 == 50.0
    assert len(data.rooms) == 2


def test_apartment_from_dict():
    data = {
        "key": "apart-test",
        "name": "Test Apartment",
        "location": "Test Location",
        "area_m2": 50.0,
        "rooms": {
            "room-1": {"name": "Living Room", "area_m2": 30.0},
            "room-2": {"name": "Bedroom", "area_m2": 20.0}
        }
    }
    apartment = Apartment(**data)
    assert apartment.key == data["key"]
    assert apartment.name == data["name"]
    assert apartment.location == data["location"]
    assert apartment.area_m2 == data["area_m2"]
    assert len(apartment.rooms) == len(data["rooms"])

    data['area_m2'] = "25m2" # Invalid field
    with pytest.raises(ValidationError):
        wrong_apartment = Apartment(**data)

def test_tenant_creation():
    tenant = Tenant(
        name="Jan Kowalski",
        apartment="A1",
        room="101",
        rent_pln=2000.0,
        deposit_pln=2000.0,
        date_agreement_from="2024-01-01",
        date_agreement_to="2024-12-31"
    )

    assert tenant.name == "Jan Kowalski"
    assert tenant.apartment == "A1"
    assert tenant.room == "101"
    assert tenant.rent_pln == 2000.0
    assert tenant.deposit_pln == 2000.0
    assert tenant.date_agreement_from == "2024-01-01"
    assert tenant.date_agreement_to == "2024-12-31"


def test_tenant_from_dict():
    data = {
        "name": "Anna Nowak",
        "apartment": "B2",
        "room": "202",
        "rent_pln": 2500.0,
        "deposit_pln": 2500.0,
        "date_agreement_from": "2024-02-01",
        "date_agreement_to": "2024-12-31"
    }

    tenant = Tenant(**data)

    assert tenant.name == "Anna Nowak"
    assert tenant.apartment == "B2"
    assert tenant.room == "202"
    assert tenant.rent_pln == 2500.0


def test_tenant_from_dict_validation_error():
    data = {
        "name": "Anna Nowak"
        # brak reszty pól → powinien być błąd
    }

    with pytest.raises(Exception):
        Tenant(**data)