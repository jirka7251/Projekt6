import pytest
from playwright.sync_api import Page, expect

# 1. TEST: Ověření titulku stránky a načtení hlavní webovky
def test_homepage_has_correct_title(page: Page):
    """Ověří, že se stránka načte a má správný titulek."""
    page.goto("https://engeto.cz/")
    
    # Očekáváme, že titulek obsahuje slovo "Engeto"
    expect(page).to_have_title(re.compile("Engeto"))

# 2. TEST: Navigace do sekce kurzů
def test_navigation_to_courses(page: Page):
    """Ověří, že kliknutí na 'Kurzy' změní URL adresu."""
    page.goto("https://engeto.cz/")
    
    # Klikneme na odkaz "Kurzy" (najdeme ho podle textu)
    # Playwright automaticky počká, až bude prvek klikatelný
    page.get_by_role("link", name="Kurzy").first.click()
    
    # Ověříme, že URL obsahuje slovo "kurzy"
    expect(page).to_have_url(re.compile(".*kurzy"))

# 3. TEST: Kontrola existence tlačítka pro kontakt
def test_contact_button_is_visible(page: Page):
    """Ověří, že tlačítko pro kontaktování je viditelné."""
    page.goto("https://engeto.cz/")
    
    # Najdeme prvek s textem "Kontakt"
    contact_link = page.get_by_role("link", name="Kontakt")
    
    # Ověříme, že je na stránce vidět
    expect(contact_link).to_be_visible()