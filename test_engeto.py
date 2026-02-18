import re
import pytest
from playwright.sync_api import Page, expect

# --- FIXTURES (Společný setup) ---

@pytest.fixture(scope="function", autouse=True)
def setup_engeto(page: Page):
    """
    Společný setup pro každý test:
    1. Otevře úvodní stránku.
    2. Vyřeší cookie lištu, pokud se objeví.
    """
    page.goto("https://engeto.cz/")
    
    # Najde tlačítko pro cookies (rozumím, souhlasím, atd.) bez ohledu na velikost písmen
    cookie_button = page.get_by_role("button", name=re.compile("rozumím|souhlasím|přijmout|akceptovat", re.I))
    
    # Pokud je lišta viditelná, klikneme na ni, aby nepřekážela v testech
    if cookie_button.is_visible():
        cookie_button.click()
    
    yield  # Zde se spustí samotné testy

# --- TESTY ---

def test_homepage_title(page: Page):
    """Test 1: Ověří titulek hlavní stránky (case-insensitive)."""
    expect(page).to_have_title(re.compile("Engeto", re.I))

def test_navigation_to_courses(page: Page):
    """Test 2: Ověří navigaci na kurzy a přítomnost klíčového slova v nadpisu H1."""
    # Klikneme na první odkaz 'Kurzy' v navigaci
    page.get_by_role("link", name="Kurzy").first.click()
    
    # Ověříme URL (používáme 'kurz', aby prošlo 'kurzy' i 'prehled-kurzu')
    expect(page).to_have_url(re.compile(".*kurz"))
    
    # Ověříme, že hlavní nadpis H1 obsahuje slovo 'kurz'
    expect(page.get_by_role("heading", level=1)).to_contain_text(re.compile("kurz", re.I))

def test_contact_link_and_destination(page: Page):
    """Test 3: Ověří funkčnost odkazu na kontakt a správný obsah kontaktní stránky."""
    contact_link = page.get_by_role("link", name="Kontakt")
    
    # 1. Kontrola, že atribut href směřuje na kontakt
    expect(contact_link).to_have_attribute("href", re.compile(".*kontakt.*"))
    
    # 2. Kliknutí na kontakt
    contact_link.click()
    
    # 3. Kontrola nadpisu H1 na cílové stránce (podle aktuálního obsahu webu)
    expect(page.get_by_role("heading", level=1)).to_contain_text(re.compile("Zeptej se", re.I))