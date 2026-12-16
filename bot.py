import re
import time
import selenium

from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def init(state, log):
    state["running"] = True

    try:
        log("Lancement de Chrome...", "info")
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=options)
        state["driver"] = driver

        log("Ouverture de Pix et ChatGPT...", "info")
        driver.get("https://educonnect.education.gouv.fr/idp/profile/SAML2/POST/SSO?execution=e1s2")

        log("Connecte-toi, va sur Pix et séléctionne la compétence que tu veux travailler puis clique sur CONTINUER", "warning")
        state["continue_flag"] = False

        while state["running"]:
            if state["continue_flag"]:
                current_url = driver.current_url
                if "cas.monbureaunumerique.fr" in current_url:
                    log("Pas connecté à Pix", "error")
                    state["continue_flag"] = False
                else:
                    break
            time.sleep(0.5)

        if not state["running"]:
            return
        
        
        
    except:
        log("Erreur lors de l'initialisation du bot", "error")