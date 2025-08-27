from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import Keys
from selenium.webdriver.support.ui import Select



class Booked_Itinerary:
    def __init__(self,driver):
        self.driver=driver
        self.my_itinerary=(By.ID, "my_itinerary")
        self.editible = (By.ID, "first_name_1522238")

    def my_itinerary_click(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.my_itinerary)).click()
        click=wait.until(EC.element_to_be_clickable(self.editible))
        click.click()
        click.send_keys(Keys.CONTROL+'a',Keys.CONTROL+'c',Keys.BACKSPACE,Keys.CONTROL+'v')
        print("It is editible")


