from selenium import webdriver
from selenium.webdriver.chrome.service import Service


def before_all(context):
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)
    context.driver = webdriver.Chrome(service=Service(), options=options)


def after_all(context):
    context.driver.close()