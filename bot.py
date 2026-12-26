import re
import time
import selenium
import socket
import pickle
from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from client import send, wait


def init(state, log):
    state["running"] = True

    if state['mode'] == "main_pc":

        try:
            log("Lancement de Chrome...", "info")
            options = webdriver.ChromeOptions()
            options.add_argument("--start-maximized")
            driver = webdriver.Chrome(options=options)
            state["driver"] = driver

            log("Ouverture de Pix", "info")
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
            
            # Type de question
            element = driver.find_element(By.CLASS_NAME,"challenge-response__instructions")
            typeDeQ = element.text
            if typeDeQ == "Séléctionnez une seule réponse.":
                typeDeR = 1
            # 1 = QCM
            if typeDeR == 1:
                log("Type de question : QCM", "info")
                send(typeDeR)

                element = driver.find_element(By.CLASS_NAME,"challenge-statement-instruction__text")
                question = element.text
                
                #résolution de la question

                send("question", question)
                log("En attente de la réponse", "info")
                answer_message = wait()
                answer = answer_message["answer"].strip().lower()
                log("Réponse reçue : " + answer, "success")

                log("Recherche de la zone des propositions", "info")
                challenge_wrapper = WebDriverWait(driver, 20).until(
                    EC.presence_of_element_located((By.CLASS_NAME, "challenge-wrapper"))
                )
                proposals = challenge_wrapper.find_elements(
                    By.CSS_SELECTOR, "p.proposal-paragraph.qcu-proposals"
                )
                log(f"{len(proposals)} proposition(s) trouvée(s)", "info")

                matching_proposal = next(
                    (proposal for proposal in proposals if proposal.text.strip().lower() == answer),
                    None,
                )
                if matching_proposal is None:
                    log("Aucune proposition ne correspond à la réponse reçue", "error")
                    return

                log("Clic sur la proposition correspondante", "info")
                matching_proposal.click()

                log("Recherche du bouton de validation", "info")
                validate_button = WebDriverWait(driver, 20).until(
                    EC.element_to_be_clickable(
                        (
                            By.CSS_SELECTOR,
                            'button.pix-button--primary[type="submit"][aria-label*="Je valide"]',
                        )
                    )
                )
                log("Validation de la réponse", "info")
                validate_button.click()
                log("Réponse validée", "success")

            
        except:
            log("Erreur lors de l'initialisation du bot", "error")

    else:

        try:
            log("Lancement de Chrome...", "info")
            options = webdriver.ChromeOptions()
            options.add_argument("--start-maximized")
            driver = webdriver.Chrome(options=options)
            state["driver"] = driver

            typeDeR = wait()
            
            # 1 = QCM
            if typeDeR == 1:
                log("Ouverture de Google", "info")
                driver.get("https://www.google.com/")

                question = wait()
                question = "pix - " + question["question"]

                search_box = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.NAME, "q")))
                search_box.click()
                search_box.send_keys(question)
                search_box.send_keys(Keys.ENTER)

                log("Question envoyée", "info")

                link_selector = 'a[href^="https://www.gauthmath.com/"]'
                gauthmath_link = None
                deadline = time.monotonic() + 60

                while state["running"] and time.monotonic() < deadline:
                    links = driver.find_elements(By.CSS_SELECTOR, link_selector)
                    if links:
                        gauthmath_link = links[0]
                        break

                    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                    time.sleep(0.5)

                if not state["running"]:
                    return
                if gauthmath_link is None:
                    log("Lien Gauthmath introuvable dans les résultats", "error")
                    return

                gauthmath_link.click()

                answer_element = WebDriverWait(driver, 30).until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, 'section[class*="answer-structure_as-content__"] p')
                    )
                )
                WebDriverWait(driver, 30).until(lambda _: answer_element.text.strip())
                answer = answer_element.text.strip().lower()

                send("answer", answer)
                log("Réponse envoyée : " + answer, "success")

        except:
            log("Erreur lors de l'initialisation du bot", "error")