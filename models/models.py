from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    username: str
    password: str
    first_name: str = "Petr"
    last_name: str = "Savinov"
    postal_code: str = "150000"

@dataclass(frozen=True)
class ProductCard:
    name: str
    price: float