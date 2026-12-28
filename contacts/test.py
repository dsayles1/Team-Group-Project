import pytest
from contacts import (
    contacts,
    add_contact,
    remove_contact,
    read_contacts,
    update_contact
)

# clear contacts before and after tests
@pytest.fixture(autouse=True)
def reset_contacts():
    contacts.clear()
    yield
    contacts.clear()
