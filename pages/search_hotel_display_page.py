from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SearchHotelDisplayPage:
    def __init__(self,driver):
        self.driver=driver
        self.location=(By.ID, "location_0")
        self.check_in=(By.ID,"arr_date_0")
        self.check_out=(By.ID,"dep_date_0")
        self.no_room=(By.ID,"rooms_0")
        self.room_type=(By.ID,"room_type_0")
        self.select=(By.ID,"radiobutton_0")
        self.continu=(By.ID,"continue")
        self.price_per_night=(By.ID,"price_night_0")
        self.total_price=(By.ID,"total_price_0")
        self.no_of_days=(By.NAME,"no_days_0")
        # --------verify title select hotel--------------------
        self.book_a_hotel_title = (By.XPATH, '(//td[@class="login_title"])[2]')
        # --------verify title booking confermation--------------------
        self.booking_confermation_title = (By.XPATH, '//td[@class="login_title"]')

    def display_hotel_location(self,location):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.location))

        displayed_hotel = self.driver.find_element(*self.location).get_attribute("value")
        if location == displayed_hotel :
            print("Location displayed in Select Hotel same as location selected in search hotel form. ")
        else:
            print("Location displayed in Select Hotel not same as location selected in search hotel form. ")

    def display_hotel_check_in_out(self,checkin_date,checkout_date):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.check_in))
        wait.until(EC.visibility_of_element_located(self.check_out))
        display_checkin_date = self.driver.find_element(*self.check_in).get_attribute("value")
        display_checkout_date = self.driver.find_element(*self.check_out).get_attribute("value")
        if (display_checkin_date == checkin_date) and (display_checkout_date==checkout_date):
            print("check-in-date and check-out dates are same as search hotel form. ")
        else:
            print("check-in-date and check-out dates are not same as search hotel form. ")

    def display_hotel_no_room(self, room_nos):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.no_room))

        displayed_no_room = self.driver.find_element(*self.no_room).get_attribute("value")
        # print(displayed_no_room)
        # print(room_nos)
        if room_nos[:2] in displayed_no_room:
            print("No of rooms displayed in Select Hotel same as No of rooms selected in search hotel form.")
        else:
            print("No of rooms displayed in Select Hotel not same as No of rooms selected in search hotel form.")

    def display_room_type(self, room_type):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.room_type))

        displayed_room_type = self.driver.find_element(*self.room_type).get_attribute("value")
        if room_type == displayed_room_type  :
            print("Room type displayed same as selected in search hotel page.")
        else:
            print("Room type displayed not same as selected in search hotel page.")

    def display_verify_price_continue(self,room_nos):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.price_per_night))
        wait.until(EC.visibility_of_element_located(self.total_price))
        wait.until(EC.visibility_of_element_located(self.no_of_days))

        price_per_night=self.driver.find_element(*self.price_per_night).get_attribute("value")
        total_price=self.driver.find_element(*self.total_price).get_attribute("value")
        no_of_days = self.driver.find_element(*self.no_of_days).get_attribute("value")
        gst=10
        print("price_per_night",price_per_night)
        print("total_price",total_price)
        print("no of days",no_of_days)
        print(room_nos)
        calculated_total=int(room_nos[:2])*int(no_of_days[:2])*int(price_per_night[6:])+gst
        print(calculated_total)

        if calculated_total == int(total_price[6:]):
            print("the total price(excl GST) is being calculated is same as (price-pernight*no-of-rooms*no-of-days) ")
        else:
            print("the total price(excl GST) is being calculated is not same as (price-pernight*no-of-rooms*no-of-days) ")

        wait.until(EC.element_to_be_clickable(self.select)).click()
        wait.until(EC.element_to_be_clickable(self.continu)).click()

    def verify_title_book_a_hotel(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.book_a_hotel_title))
        tit=self.driver.find_element(*self.book_a_hotel_title)
        print(tit.text.strip())
        print(self.driver.title)
        if tit.text.strip() in self.driver.title:
            print("verified Title of book a hotel Page reflects the page objective.")
        else:
            print("verified Title of book a hotel Page not reflects the page objective.")

    def verify_title_booking_confermation(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.booking_confermation_title))
        tit=self.driver.find_element(*self.booking_confermation_title)
        print(tit.text.strip())
        print(self.driver.title)
        if tit.text.strip() in self.driver.title:
            print("verified Title of booking confermation Page reflects the page objective.")
        else:
            print("verified Title of booking confermation Page not reflects the page objective.")
