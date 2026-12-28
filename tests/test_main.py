import subprocess
import sys
from main import main_menu, handle_choice

from main import main_menu, handle_choice

def test_main_menu_display(capsys):
    main_menu()
    captured = capsys.readouterr()
    
    assert "EAGLE MOBILE" in captured.out
    assert "1. Manage Contacts" in captured.out
    assert "2. Internet Search" in captured.out
    assert "3. Manage Task" in captured.out
    assert "4. Exit" in captured.out        
    
def test_contacts_selection(capsys):
    handle_choice("1")
    captured = capsys.readouterr()

    assert "Opening Contacts..." in captured.out    
    
def test_internet_selection(capsys):
    handle_choice("2")
    captured = capsys.readouterr()

    assert "Internet Search..." in captured.out    
    
def test_tasks_selection(capsys):
    handle_choice("3")
    captured = capsys.readouterr()

    assert "Opening Task Manager..." in captured.out   
    
def test_exit_selection(capsys):
    result = handle_choice("4")
    captured = capsys.readouterr()

    assert "Exiting..." in captured.out
    assert result is False


def test_invalid_selection(capsys):
    result = handle_choice("5")
    captured = capsys.readouterr()

    assert "Invalid option." in captured.out
    assert result is True

def test_internet_selection():
    result = subprocess.run(
        [sys.executable, "-c",
         "from main import handle_choice; handle_choice('2')"],
        input="3\n",
        text=True,
        capture_output=True,
        timeout=5
    )

    assert result.returncode == 0
    assert "Search Options:" in result.stdout
    
def test_tasks_selection():
    result = subprocess.run(
        [sys.executable, "-c",
         "from main import handle_choice; handle_choice('3')"],
        input="0\n",
        text=True,
        capture_output=True,
        timeout=5
    )

    assert result.returncode == 0
    assert "View Tasks" in result.stdout        