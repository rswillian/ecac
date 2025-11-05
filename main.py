from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService  
from selenium.webdriver.chrome.options import Options

url = "https://cav.receita.fazenda.gov.br/autenticacao/login"

def chrome() -> webdriver.Chrome:
    driver_path = '/path/to/chromedriver'  # Update this path as necessary
    options = Options()
    
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('start-maximized')
    
    service = ChromeService(executable_path=driver_path)
    
    driver = webdriver.Chrome(service=service, options=options)
    
    return driver

navegador = chrome()
navegador.get(url)

