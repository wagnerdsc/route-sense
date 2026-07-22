"""Synthetic catalogs — no real PII."""

from __future__ import annotations

REGION_SEED = [
    ("Centro", "CENTRO"),
    ("Setor Bueno", "BUENO"),
    ("Setor Marista", "MARISTA"),
    ("Campinas", "CAMPINAS"),
    ("Jardim Goiás", "JGOIAS"),
    ("Setor Oeste", "OESTE"),
    ("Nova Suíça", "NSUICA"),
    ("Parque Amazônia", "PAMAZ"),
    ("Universitário", "UNIVER"),
    ("Aeroporto", "AERO"),
    ("Pedro Ludovico", "PLUD"),
    ("Coimbra", "COIMBRA"),
]

LOCATION_TYPES = ("park", "campus", "business", "mall", "square")

LOCATION_NAME_PREFIXES = (
    "Praça",
    "Parque",
    "Campus",
    "Shopping",
    "Estação",
    "Mercado",
    "Torre",
    "Boulevard",
)

FIRST_NAMES = (
    "Ana", "Bruno", "Carla", "Diego", "Elena", "Felipe", "Giovana", "Hugo",
    "Iris", "Joao", "Karen", "Lucas", "Marina", "Nicolas", "Olivia", "Paulo",
    "Quezia", "Rafael", "Sofia", "Tiago", "Ursula", "Vitor", "Wendy", "Yuri",
    "Zelia", "Amanda", "Caio", "Debora", "Eduardo", "Fernanda",
)

LAST_NAMES = (
    "Almeida", "Barbosa", "Cardoso", "Dias", "Esteves", "Farias", "Gomes",
    "Hahn", "Ibrahim", "Justo", "Klein", "Lopes", "Mendes", "Nogueira",
    "Oliveira", "Pires", "Queiroz", "Ramos", "Silva", "Teixeira", "Uchoa",
    "Vieira", "Wagner", "Xavier", "Yamamoto", "Zanetti",
)

PRODUCT_DEFS = (
    ("ESP-S", "Espresso Single", "coffee", 8.0, 2.5),
    ("ESP-D", "Espresso Double", "coffee", 10.0, 3.0),
    ("AME-M", "Americano Medium", "coffee", 12.0, 3.5),
    ("LAT-M", "Latte Medium", "coffee", 16.0, 5.0),
    ("CAP-M", "Cappuccino Medium", "coffee", 15.0, 4.5),
    ("MOC-M", "Mocha Medium", "coffee", 18.0, 6.0),
    ("CLT-M", "Cold Brew Medium", "coffee", 17.0, 5.5),
    ("CHA-V", "Chá Verde", "tea", 11.0, 2.0),
    ("CHA-H", "Chá Hibisco", "tea", 11.0, 2.0),
    ("CHA-C", "Chá Camomila", "tea", 10.0, 1.8),
    ("CRO-P", "Croissant Plain", "food", 14.0, 4.0),
    ("CRO-C", "Croissant Chocolate", "food", 16.0, 5.0),
    ("PÃO-Q", "Pão de Queijo", "food", 9.0, 2.5),
    ("BRO-A", "Brownie", "food", 13.0, 3.5),
    ("SAND-C", "Sanduíche Caprese", "food", 22.0, 8.0),
    ("AGU-5", "Água 500ml", "other", 6.0, 1.5),
    ("SUC-L", "Suco Laranja", "other", 12.0, 4.0),
    ("REF-C", "Refresco Citrus", "other", 10.0, 3.0),
    ("COO-V", "Cookie Baunilha", "food", 8.0, 2.0),
    ("MUF-B", "Muffin Blueberry", "food", 12.0, 3.5),
    ("FLT-P", "Filter Pour-over", "coffee", 14.0, 4.0),
    ("MAC-M", "Macchiato", "coffee", 13.0, 3.5),
    ("AFF-S", "Affogato", "coffee", 19.0, 6.5),
    ("CHA-G", "Chá Gengibre", "tea", 11.0, 2.2),
    ("BAG-S", "Bagel Salgado", "food", 15.0, 4.5),
    ("YOG-G", "Iogurte Granola", "food", 14.0, 4.0),
    ("CHA-M", "Chá Mate Gelado", "tea", 12.0, 2.5),
    ("CAF-G", "Café Gelado", "coffee", 15.0, 4.0),
    ("TOA-A", "Torrada Abacate", "food", 20.0, 7.0),
    ("COM-B", "Combo Brunche", "food", 32.0, 12.0),
)

VEHICLE_NAMES = (
    "Café Itinerante Alpha",
    "Bean Rover",
    "Espresso Express",
    "Latte Locomotive",
    "Mocha Mobile",
    "Brew Bus",
    "Cappuccino Cruiser",
    "Filter Fleet",
    "Cold Brew Cart",
    "Aroma Trailer",
)

REVIEW_COMMENTS = (
    "Café excelente, voltarei!",
    "Atendimento rápido e simpático.",
    "Fila um pouco longa no horário de pico.",
    "O latte estava perfeito.",
    "Preço justo para a qualidade.",
    "Gostei do ponto perto do parque.",
    "Pão de queijo impecável.",
    "Poderia ter mais opções sem lactose.",
    "Van bem organizada e limpa.",
    "Experiência nota dez.",
)

WEATHER_CONDITIONS = ("clear", "clouds", "rain", "humid")
PAYMENT_METHODS = ("pix", "card", "cash")
LOYALTY_TIERS = ("bronze", "silver", "gold")
VEHICLE_STATUSES = ("active", "active", "active", "maintenance")
