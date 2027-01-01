from playwright.sync_api import sync_playwright
import time

URL_STREAMLIT = "https://cc-asaf-ff7jddj566x2z75appux3kp.streamlit.app/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    print(f"Ouverture de {URL_STREAMLIT}...")
    page.goto(URL_STREAMLIT, timeout=60000)
    time.sleep(10)

    # Si l'application dort, clique automatiquement sur le bouton bleu de réveil
    bouton_reveil = page.locator("button:has-text('Yes, get this app back up!')")
    if bouton_reveil.count() > 0:
        print("Application en veille détectée -> Clic sur le bouton de réveil...")
        bouton_reveil.first.click()
        time.sleep(30)
    else:
        print("Application déjà réveillée et active !")

    browser.close()

