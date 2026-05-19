import pytest
from computer import Computer
from pydantic import ValidationError


def test_computer_valid():
    laptop = Computer(brand="apple", ram_gb=16, hard_drive_gb=512)
    assert laptop.brand == "apple"
    assert laptop.ram_gb == 16
    assert laptop.hard_drive_gb == 512


# test_computer_valid: construct a valid Computer and assert each of the three fields holds the value you passed in.
# test_computer_rejects_string_ram: assert that passing a string for ram_gb raises ValidationError. Use pytest.raises.
# test_computer_requires_brand: assert that constructing a Computer without a brand argument raises ValidationError.


def test_computer_rejects_string_ram():
    with pytest.raises(ValidationError):
        Computer(brand="apple", ram_gb="thirty two", hard_drive_gb=512)


def test_computer_requires_brand():
    with pytest.raises(ValidationError):
        Computer(ram_gb=16, hard_drive_gb=512)
