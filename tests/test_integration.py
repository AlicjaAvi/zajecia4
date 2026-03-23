import pytest
from src.models import Apartment
from src.manager import Manager
from src.models import Parameters
from src.models import Tenant

def test_load_data():
    parameters = Parameters()
    manager = Manager(parameters)
    assert isinstance(manager.apartments, dict)
    assert isinstance(manager.tenants, dict)
    assert isinstance(manager.transfers, list)
    assert isinstance(manager.bills, list)

    for apartment_key, apartment in manager.apartments.items():
        assert isinstance(apartment, Apartment)
        assert apartment.key == apartment_key

def test_all_tenants_loaded_from_json():
    params = Parameters(
        apartments_json_path="data/apartments.json",
        tenants_json_path="data/tenants.json",
        transfers_json_path="data/transfers.json",
        bills_json_path="data/bills.json"
    )
    manager = Manager(params)
    tenants = manager.tenants 

    expected_names = [
        "Jan Nowak",
        "Anna Nowak",
        "Adam Kowalski",
        "Ewa Adamska",
    ]

    for tenant_id, tenant in tenants.items():
        assert tenant.name in expected_names, \
            f"Nie znaleziono najemcy {tenant.name} w JSON"