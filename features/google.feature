Feature: Ouverture d’une page
    Scenario: Vérifier le titre de Google
        Given j'ouvre le navigateur
        When je vais sur "https://www.google.com"
        Then le titre contient "Google"