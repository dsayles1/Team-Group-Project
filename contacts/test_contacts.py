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

# adding contact works
def test_add_contact():
    add_contact("dabuz", "23234245")
    
    assert len(contacts) == 1
    assert contacts[0]["name"] == "dabuz"
    assert contacts[0]["number"] == "23234245"

def test_add_multiple_contacts():
    add_contact("John", "123")
    add_contact("Jane", "456")

    assert len(contacts) == 2
    assert contacts[0]["name"] == "John"
    assert contacts[1]["name"] == "Jane"
    
def test_read_empty_contacts():
    assert read_contacts() == []
    
def test_read_contacts():
    add_contact("John", "123")
    add_contact("Jane", "456")

    expected = [
        {"name": "John", "number": "123"},
        {"name": "Jane", "number": "456"}
    ]

    assert read_contacts() == expected

def test_remove_contact():
    add_contact("John", "123")

    remove_contact("123")

    assert len(contacts) == 0

def test_remove_multiple_contacts():
    add_contact("John", "123")
    add_contact("Jane", "456")
    add_contact("Bob", "789")

    remove_contact("456")

    assert len(contacts) == 2
    assert contacts == [
        {"name": "John", "number": "123"},
        {"name": "Bob", "number": "789"}
    ]

def test_remove_nonexistent_contact():
    add_contact("John", "123")

    remove_contact("999")

    assert len(contacts) == 1
    assert contacts[0]["number"] == "123"

def test_remove_from_empty_contacts():
    remove_contact("123")

    assert contacts == []

def test_update_by_number(monkeypatch):
    add_contact("John", "123")

    inputs = iter(["", "123", "Johnny", "456"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )

    update_contact()

    assert contacts[0]["name"] == "Johnny"
    assert contacts[0]["number"] == "456"

def test_update_nonexistent_contact(monkeypatch):
    add_contact("John", "123")

    inputs = iter(["Bob", ""])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )

    update_contact()

    assert contacts == [
        {"name": "John", "number": "123"}
    ]


