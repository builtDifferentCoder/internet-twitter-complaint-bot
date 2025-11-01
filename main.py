from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

PROMISED_DOWN=150
PROMISED_UP=10
CHROME_DRIVER_PATH="C:/chromedriver-win64/chromedriver.exe"
TWITTER_EMAIL="acecoder794@gmail.com"
TWITTER_PASSWORD="acecoder794"

service = Service(CHROME_DRIVER_PATH)

class InternetTwitterComplaintBot:
    def __init__(self):
        self.driver = webdriver.Chrome(service=service)
        self.up=0
        self.down=0

    def get_internet_speed(self):
        self.driver.get("https://www.speedtest.net/")
        speed_button=self.driver.find_element(By.CSS_SELECTOR,
                                              value=".start-button a")
        time.sleep(5)
        speed_button.click()
        time.sleep(120)
        self.up=self.driver.find_element(By.XPATH,value='//*['
                                                        '@id="container"]/div/div[3]/div/div/div/div[2]/div[3]/div[3]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span').text
        self.down=self.driver.find_element(By.XPATH,value='//*['
                                                          '@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span').text


    def tweet_at_provider(self):
        self.driver.get("https://x.com/i/flow/login?lang=en-id")
        time.sleep(5)
        self.driver.find_element(By.NAME,value="text").send_keys(TWITTER_EMAIL)
        self.driver.find_element(By.XPATH,value='//*['
                                                '@id="layers"]/div/div/div/div/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div/div/div/button[2]').click()
        time.sleep(5)
        input_password=self.driver.find_element(By.XPATH,value='//*['
                                                       '@id="layers"]/div/div/div/div/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div[1]/div/div/div[3]/div/label/div/div[2]/div[1]/input')
        input_password.send_keys(TWITTER_PASSWORD)
        input_password.send_keys(Keys.ENTER)
        time.sleep(10)

        tweet=self.driver.find_element(By.XPATH,value='//*[@id="react-root"]/div/div/div[2]/main/div/div/div/div/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/div[1]/div/div/div/div/div/div/div/div/div/div/div/div[1]/div/div/div/div/div/div[2]/div/div/div/div')
        tweet.send_keys(f"Hey my promised internet download speed is"
                        f" {PROMISED_DOWN} and promised upload speed is "
                        f"{PROMISED_UP} while actual speed for upload is "
                        f"{self.up} and download speed is {self.down}.")
        time.sleep(5)
        self.driver.find_element(By.XPATH,value='//*['
                                                            '@id="react-root"]/div/div/div[2]/main/div/div/div/div/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/div[2]/div[2]/div/div/div/button').click()
        time.sleep(5)



bot=InternetTwitterComplaintBot()
bot.get_internet_speed()
bot.tweet_at_provider()