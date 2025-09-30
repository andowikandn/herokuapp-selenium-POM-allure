
## Overview

A brief project does and who it's for Web automation testing authentication services till end to end.


## Tools

- Selenium
- Python
- Pytest
- Allure Report

## Installation

First of all create your folder project, makesure already installed Python, and Allure.

Create virtual environment
```bash
  python3 -m venv env_name
```
    
Activation virtual environment
```bash
  source env_name/bin/activate
```

Install Selenium
```bash
  pip3 install selenium
```

Install Pytest+Allure
```bash
  pip3 allure-pytest
```

Makesure already installed
```bash
  pip3 list
```
Output:
```bash
  pytest                8.4.2
  selenium              4.35.0
  allure-pytest         2.15.0
```

## How to Run

```bash
  pytest
  allure serve reports
```
