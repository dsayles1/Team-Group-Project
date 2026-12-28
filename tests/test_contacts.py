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
def test_add_contact(monkeypatch):
    inputs = iter(["dabuz", "23234245"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )
    
    add_contact()
    
    assert len(contacts) == 1
    assert contacts[0]["name"] == "dabuz"
    assert contacts[0]["number"] == "23234245"

def test_add_multiple_contacts(monkeypatch):
    inputs = iter(["John", "123", "Jane", "456"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )
    add_contact()
    add_contact()

    assert len(contacts) == 2
    assert contacts[0]["name"] == "John"
    assert contacts[1]["name"] == "Jane"
    
def test_read_empty_contacts():
    assert read_contacts() == []
    
def test_read_contacts(monkeypatch):
    inputs = iter(["John", "123", "Jane", "456"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )
    add_contact()
    add_contact()

    expected = [
        {"name": "John", "number": "123"},
        {"name": "Jane", "number": "456"}
    ]

    assert read_contacts() == expected

def test_remove_contact(monkeypatch):
    inputs = iter(["John", "123", "123"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )    
    add_contact()

    remove_contact()

    assert len(contacts) == 0

def test_remove_multiple_contacts(monkeypatch):
    inputs = iter(["John", "123", "Jane", "456", "Bob", "789", "456"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )    
    add_contact()
    add_contact()
    add_contact()

    remove_contact()

    assert len(contacts) == 2
    assert contacts == [
        {"name": "John", "number": "123"},
        {"name": "Bob", "number": "789"}
    ]

def test_remove_nonexistent_contact(monkeypatch):
    inputs = iter(["John", "123", "999"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )     
    add_contact()

    remove_contact()

    assert len(contacts) == 1
    assert contacts[0]["number"] == "123"

def test_remove_from_empty_contacts(monkeypatch):
    inputs = iter(["123"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )    
    remove_contact()

    assert contacts == []

def test_update_by_number(monkeypatch):  

    inputs = iter(["John", "123", "", "123", "Johnny", "456"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )
    
    add_contact()
    update_contact()

    assert contacts[0]["name"] == "Johnny"
    assert contacts[0]["number"] == "456"

def test_update_nonexistent_contact(monkeypatch):
    inputs = iter(["John", "123", "Bob", ""])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )
    add_contact()
    update_contact()

    assert contacts == [
        {"name": "John", "number": "123"}
    ]


