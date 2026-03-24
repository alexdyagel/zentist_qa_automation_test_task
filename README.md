# Zentist QA Automation Test Project

## Project Overview

This project contains automated UI tests written in Python
using Playwright for https://the-internet.herokuapp.com.



---

## Setup

### Create and activate virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```
### Install Python dependencies
```bash
pip install -r requirements.txt
```


## Run Tests

### Run all tests with detailed output
```bash
pytest -vv
```

> Note: You can change URL and credentials in pytest.ini file

## Test Scenarios 
Scenario 1 - Main Page
1) Open Main Page
2) Assert page has title
3) Assert page has ‘Fork me on Github’ element
4) Assert page content contains 44 links

Scenario 2 - Login Page
1) Open Main Page
2) Navigate to Login Page by clicking on ‘Form Authentication’ link
3) Automate sufficient amount of test cases to make sure it’s impossible to login by providing invalid credentials


Scenario 3 - Login to the site
1) Open Login page
2) Login with valid credentials
3) Assert user in on the /security page
4) Assert page has title and content
5) Assert page has “Logout” button
6) Logout
7) Assert user logged out
