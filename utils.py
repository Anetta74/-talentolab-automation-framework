from selenium.webdriver.common.by import By
import time

def login(driver):
    driver.get("https://www.saucedemo.com/")

     driver.find_element(By.ID,"user-name").send_keys("standard_user")
     driver.find_element(By.ID,"password").send_keys("secret_sauce")
     driver.find_element(By.ID,"login-button").click()

     time.sleep(2)

def Agregar Producto a carrito  
    driver.find_element(By.CCS_SELECTOR, "Inventory_Item_button")

import logging
import pathlib

audit_dir = pathlib.Path('logs')
audit_dir.mkdir(exist_ok=True)

log_file = audit_dir/ 'suite.log'

logger = logging.getLogger("TalentoTech")
logger.setLevel(logging.INFO)

if not logger.handlers:
    file_handler = logging.FileHandler(log_file,mode="a", encoding="utf-8")

    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)