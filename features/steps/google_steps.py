from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.edge.service import Service

EDGEDRIVER_PATH = "C:\edgedriver\msedgedriver.exe"
@given("j'ouvre le navigateur")
def step_open_browser(context):
    service = Service(EDGEDRIVER_PATH)
    context.driver = webdriver.Edge(service=service)
    
@when('je vais sur "{url}"')
def step_go_to_url(context, url):
    context.driver.get(url)
    
@then('le titre contient "{text}"')
def step_check_title(context, text):
    assert text in context.driver.title
    context.driver.quit()
