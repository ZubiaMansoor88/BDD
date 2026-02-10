from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service


@given(u'User is on login page')
def step_impl(context):
    context.driver.get("https://thetestingworld.com/testings/")


@when(u'User enters username "<User Name>"')
def step_impl(context):
    context.driver.find_element(By.NAME, "fld_username").send_keys("Zubia Mansoor")


@when(u'User enters email id "<Email>"')
def step_impl(context):
    context.driver.find_element(By.NAME, "fld_email").send_keys("zubia@gmail.com")


@when(u'User enters password')
def step_impl(context):
    context.driver.find_element(By.NAME, "fld_password").send_keys("1q2w3e4r")


@when(u'User click on signup button')
def step_impl(context):
    context.driver.find_element(By.XPATH, '//*[@id="tab-content1"]/form/div/input[2]').click()


@then(u'User should be registered successfully')
def step_impl(context):
    print("registered")


@when(u'User enters username')
def step_impl(context):
    print("not registered")


@when(u'User enters email id')
def step_impl(context):
    print("not registered")
