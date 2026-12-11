import pytest

from app.categories import CATEGORY_ORDER, categorize
from app.pricing import normalize_name


@pytest.mark.parametrize(
    "name,expected",
    [
        ("tomato", "Vegetables"),
        ("tomatoes", "Vegetables"),
        ("cucumber", "Vegetables"),
        ("גמבה", "Vegetables"),
        ("גמבות", "Vegetables"),
        ("apple", "Fruit"),
        ("banana", "Fruit"),
        ("milk", "Dairy & Eggs"),
        ("cheddar cheese", "Dairy & Eggs"),
        ("chicken breast", "Meat & Fish"),
        ("salmon", "Meat & Fish"),
        ("פסטרמה", "Meat & Fish"),
        ("bread", "Bakery"),
        ("rice", "Pantry"),
        ("מלפפון במלח", "Pantry"),
        ("תירס שימורים", "Pantry"),
        ("טונה שימורים", "Meat & Fish"),  # strong head noun wins over "שימורים"
        ("סלמון שימורים", "Pantry"),  # explicit override beats the strong head noun
        ("סלמונים שימורים", "Pantry"),  # plural form
        ("סלמון", "Meat & Fish"),  # ...but plain salmon is unaffected
        ("מלפפון בחוץ", "Pantry"),
        ("מלפפונים בחוץ", "Pantry"),  # plural form
        ("עגבניה במלח", "Pantry"),  # singular form (was missing before)
        ("מלפפון בחומץ", "Pantry"),  # "בחוץ" was a mis-transcription of "בחומץ"
        ("מלפפונים בחומץ", "Pantry"),  # plural form
        ("מלפפון", "Vegetables"),  # ...but plain cucumber is unaffected
        ("frozen pizza", "Frozen"),
        ("טבעות בצל", "Frozen"),
        ("בצל", "Vegetables"),  # plain onion is unaffected
        ("orange juice", "Beverages"),
        ("סלט כרוב אדום", "Chilled"),
        ("סלטי כרוב אדום", "Chilled"),
        ("כרוב אדום", "Vegetables"),  # raw cabbage (no סלט) is unaffected
        ("חומוס", "Chilled"),
        ("חומוס משומר", "Pantry"),  # canned chickpeas stays Pantry
        ("סלט חומוס", "Chilled"),  # regression guard
        ("סלט טחינה", "Chilled"),  # regression guard
        ("סלט חציל במיונז", "Chilled"),
        ("סלטי חציל במיונז", "Chilled"),  # plural form
        ("חציל", "Vegetables"),  # plain eggplant is unaffected
        ("chocolate", "Snacks"),
        ("וופלים", "Sweets"),
        ("אפיפית", "Sweets"),
        ("ופל", "Sweets"),
        ("ביצי קינדר", "Sweets"),
        ("ביצת קינדר", "Sweets"),
        ("קינדר", "Sweets"),
        ("סניקרס", "Snacks"),  # other Snacks are unaffected by moving קינדר out
        ("כוסות נייר", "Disposables"),
        ("כוס נייר", "Disposables"),
        ("בורקס", "Bakery"),
        ("בורקסים", "Bakery"),
        ("בורקס קפוא", "Frozen"),
        ("בורקסים קפואים", "Frozen"),
        ("בורקס פיצה קפוא", "Frozen"),
        ("בורקסי פיצה קפואים", "Frozen"),  # plural form
        ("toilet paper", "Household"),
        ("paper towel", "Household"),  # unaffected by the new Disposables category
        ("מלח למדיח", "Household"),
        ("מלח", "Pantry"),  # plain table salt is unaffected
        ("toothpaste", "Personal Care"),
        ("ערגליות תות", "Snacks"),
        ("תות", "Fruit"),  # plain strawberry is unaffected
        ("עגבניות muti מקולפות", "Pantry"),
        ("עגבניות", "Vegetables"),  # plain tomatoes (no muti) unaffected
        ("שניצל ברוקולי", "Frozen"),
        ("שניצלי ברוקולי", "Frozen"),  # plural form
        ("שניצל", "Meat & Fish"),  # plain schnitzel is unaffected
        ("ברוקולי", "Vegetables"),  # plain broccoli is unaffected
        ("לבאנה", "Dairy & Eggs"),
        ("בולגרית", "Dairy & Eggs"),
        ("flux capacitor", "Other"),
    ],
)
def test_categorize(name, expected):
    assert categorize(normalize_name(name)) == expected


def test_all_categories_known():
    for name in ["milk", "bread", "widget"]:
        assert categorize(normalize_name(name)) in CATEGORY_ORDER
