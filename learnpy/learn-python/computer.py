from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints

brand_correct = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True, min_length=1, max_length=50
    ),  # this will automatically strip whitespace and validate that the brand is not blank and has a max length of 50 characters
]


class Computer(BaseModel):
    brand: brand_correct
    ram_gb: int = Field(..., gt=0)
    hard_drive_gb: int = Field(..., gt=0)


# Create a valid instance:
laptop = Computer(brand="apple", ram_gb=16, hard_drive_gb=512)
print(laptop)

# Create an invalid instance (this will raise a validation error):
try:
    bad = Computer(brand="apple", ram_gb=32, hard_drive_gb=512)
except Exception as e:
    print(e)

# Part 3: Tests
# Create tests/test_computer.py. Write three tests:

# test_computer_valid: construct a valid Computer and assert each of the three fields holds the value you passed in.
# test_computer_rejects_string_ram: assert that passing a string for ram_gb raises ValidationError. Use pytest.raises.
# test_computer_requires_brand: assert that constructing a Computer without a brand argument raises ValidationError.
# Run the suite:
