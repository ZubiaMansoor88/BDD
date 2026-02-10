Feature: Verifying registration functionality

    @sanity
    Scenario: Registration with valid data
        Given User is on login page
        When User enters username
        And User enters email id
        And User enters password
        And User click on signup button
        Then User should be registered successfully

    @smoke
    Scenario: Registration with duplicate user name
        Given User is on login page
        When User enters username
        And User enters email id
        And User enters password
        And User click on signup button



