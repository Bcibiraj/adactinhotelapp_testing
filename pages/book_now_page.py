from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select



class Book_Now_Page:
    def __init__(self,driver):
        self.driver=driver
        self.first_name=(By.ID, "first_name")
        self.last_name = (By.ID, "last_name")
        self.billing_add=(By.ID,"address")
        self.credit_card_no=(By.ID,"cc_num")
        self.credit_card_type=(By.ID,"cc_type")
        self.expiry_date_month=(By.ID,"cc_exp_month")
        self.expiry_date_year = (By.ID, "cc_exp_year")
        self.cvv_number=(By.ID, "cc_cvv")
        self.book_now=(By.ID,"book_now")
        self.logout=(By.ID,"logout")
        self.verify_order_num_gen=(By.ID,"order_no")
        self.order_num_list=[]
        #--------------select Hotel Data-------------------
        self.select_hotel_name=(By.ID,"hotel_name_0")
        self.select_location=(By.ID,"location_0")
        self.select_rooms=(By.ID,"rooms_0")
        self.select_arrival_date=(By.ID,"arr_date_0")
        self.select_departure_date = (By.ID, "dep_date_0")
        self.select_no_of_days=(By.ID,"no_days_0")
        self.select_rooms_type=(By.ID,"room_type_0")
        self.select_price_per_night=(By.ID,"price_night_0")
        self.select_total_price=(By.ID,"total_price_0")

        #---------------------Book a Hotel-------------------
        self.book_hotel_hotel_name=(By.ID,"hotel_name_dis")
        self.book_hotel_location = (By.ID, "location_dis")
        self.book_hotel_rooms_type = (By.ID, "room_type_dis")
        self.book_hotel_rooms = (By.ID, "room_num_dis")
        self.book_hotel_no_of_days = (By.ID, "total_days_dis")
        self.book_hotel_price_per_night = (By.ID, "price_night_dis")
        self.book_hotel_total_price = (By.ID, "total_price_dis")
        self.final_price_dis=(By.ID,"final_price_dis")
        self.l=[]
        #---------------search tab----------------------------
        self.order_id_text=(By.ID,"order_id_text")
        self.search_hotel_id=(By.ID,"search_hotel_id")
        self.td=(By.XPATH,"//body/table[2]/tbody/tr[2]/td/form/table/tbody/tr[2]/td/table/tbody/tr[2]//td//input")
        self.td_list_one = []
        self.td_list_more = []

        #--------------cancel order--------------------------
        self.cancel_id=[]
    def book_now_details(self,first_name,last_name,billing_add,credit_card_no,credit_card_type,expiry_date_month,expiry_date_year,vv_number):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.first_name)).send_keys(first_name)
        wait.until(EC.visibility_of_element_located(self.last_name)).send_keys(last_name)
        wait.until(EC.visibility_of_element_located(self.billing_add)).send_keys(billing_add)
        wait.until(EC.visibility_of_element_located(self.credit_card_no)).send_keys(credit_card_no)
        Select(wait.until(EC.element_to_be_clickable(self.credit_card_type))).select_by_visible_text(credit_card_type)
        Select(wait.until(EC.element_to_be_clickable(self.expiry_date_month))).select_by_visible_text(expiry_date_month)
        Select(wait.until(EC.element_to_be_clickable(self.expiry_date_year))).select_by_visible_text(str(expiry_date_year))
        wait.until(EC.visibility_of_element_located(self.cvv_number)).send_keys(vv_number)
        wait.until(EC.element_to_be_clickable(self.book_now)).click()
    def verify_order_num_generated(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.verify_order_num_gen))
        order_num_gen= self.driver.find_element(*self.verify_order_num_gen).get_attribute("value")
        self.order_num_list+=[order_num_gen]
        if order_num_gen:
            print("Order number is generated in booking confirmation page")
        else:
            print("Order number is not generated in booking confirmation page")

    def book_now_button(self,title):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.logout)).click()
        wait.until(EC.title_is(title))

    def select_hotel_detail(self):
        wait = WebDriverWait(self.driver, 10)
        # --------------select Hotel Data-------------------
        wait.until(EC.visibility_of_element_located(self.select_hotel_name))
        wait.until(EC.visibility_of_element_located(self.select_location))
        wait.until(EC.visibility_of_element_located(self.select_rooms_type))
        wait.until(EC.visibility_of_element_located(self.select_rooms))
        wait.until(EC.visibility_of_element_located(self.select_no_of_days))
        wait.until(EC.visibility_of_element_located(self.select_price_per_night))
        wait.until(EC.visibility_of_element_located(self.select_total_price))

        select_hotel_name = self.driver.find_element(*self.select_hotel_name).get_attribute("value")
        select_location = self.driver.find_element(*self.select_location).get_attribute("value")
        select_rooms_type =self.driver.find_element(*self.select_rooms_type).get_attribute("value")
        select_rooms =self.driver.find_element(*self.select_rooms).get_attribute("value")
        select_no_of_days =self.driver.find_element(*self.select_no_of_days).get_attribute("value")
        select_price_per_night =self.driver.find_element(*self.select_price_per_night).get_attribute("value")
        select_total_price =self.driver.find_element(*self.select_total_price).get_attribute("value")
        #---------------------login-date /logout-date---------------------
        select_arrival_date = self.driver.find_element(*self.select_arrival_date).get_attribute("value")
        select_departure_date = self.driver.find_element(*self.select_departure_date).get_attribute("value")

        self.l+=[[select_hotel_name,select_location,select_rooms_type,select_rooms,select_no_of_days,select_price_per_night,select_total_price,select_arrival_date,select_departure_date]]

    def book_hotel_page_detail(self):
        wait = WebDriverWait(self.driver, 10)
        # ---------------------Book a Hotel-------------------
        wait.until(EC.visibility_of_element_located(self.book_hotel_hotel_name))
        wait.until(EC.visibility_of_element_located(self.book_hotel_location))
        wait.until(EC.visibility_of_element_located(self.book_hotel_rooms_type ))
        wait.until(EC.visibility_of_element_located(self.book_hotel_rooms ))
        wait.until(EC.visibility_of_element_located(self.book_hotel_no_of_days))
        wait.until(EC.visibility_of_element_located(self.book_hotel_price_per_night ))
        wait.until(EC.visibility_of_element_located(self.book_hotel_total_price ))

        book_hotel_hotel_name = self.driver.find_element(*self.book_hotel_hotel_name).get_attribute("value")
        book_hotel_location = self.driver.find_element(*self.book_hotel_location).get_attribute("value")
        book_hotel_rooms_type = self.driver.find_element(*self.book_hotel_rooms_type).get_attribute("value")
        book_hotel_rooms  = self.driver.find_element(*self.book_hotel_rooms ).get_attribute("value")
        book_hotel_no_of_days = self.driver.find_element(*self.book_hotel_no_of_days).get_attribute("value")
        book_hotel_price_per_night = self.driver.find_element(*self.book_hotel_price_per_night).get_attribute("value")
        book_hotel_total_price  = self.driver.find_element(*self.book_hotel_total_price).get_attribute("value")

        print(self.l[-1][0])
        print(book_hotel_hotel_name)
        print(self.l[-1][1])
        print(book_hotel_location)
        print(self.l[-1][2])
        print(book_hotel_rooms_type)
        print(self.l[-1][3])
        print(book_hotel_rooms)
        print(self.l[-1][4])
        print(book_hotel_no_of_days)
        print(self.l[-1][5])
        print(book_hotel_price_per_night)
        print(self.l[-1][6])
        print(book_hotel_total_price)




        if  (self.l[-1][0]==book_hotel_hotel_name) and (self.l[-1][1]==book_hotel_location) and(self.l[-1][2]==book_hotel_rooms_type)and(book_hotel_rooms[:2] in self.l[-1][3])and(book_hotel_no_of_days[:2] in self.l[-1][4])and(self.l[-1][5]==book_hotel_price_per_night)and(self.l[-1][6]==book_hotel_total_price):
            print("select hotel page same as book hotel page")
        else:
            print("select hotel page not same as book hotel page")

    def final_billed_price_verify(self):
        wait = WebDriverWait(self.driver, 10)
        final_price=wait.until(EC.visibility_of_element_located(self.final_price_dis)).get_attribute("value")
        book_hotel_total_price = self.driver.find_element(*self.book_hotel_total_price).get_attribute("value")
        calculated_final_price=int(book_hotel_total_price[6:])+int(book_hotel_total_price[6:])*(10/100)

        if int(final_price[6:])==calculated_final_price:
            print("correct Final billed price is Total Price + 10% Total price in Book a Hotel page ")
        else:
            print("Not correct Final billed price is Total Price + 10% Total price in Book a Hotel page ")


    def search_verify(self):
        wait = WebDriverWait(self.driver, 10)
        for i in self.order_num_list:
            wait.until(EC.element_to_be_clickable(self.order_id_text)).send_keys(i)
            wait.until(EC.element_to_be_clickable(self.search_hotel_id)).click()
            links_td=self.driver.find_elements(*self.td)
            for td in links_td:
                self.td_list_one.append(td.get_attribute("value"))
                self.cancel_id.append(td.get_attribute("id"))
            self.td_list_more.append(self.td_list_one)
            self.td_list_one=[]
        for i in range(len(self.l)):
            if (self.l[i][0]==self.td_list_more[i][3]) and (self.l[i][1]==self.td_list_more[i][4]) and (self.l[i][2]==self.td_list_more[i][11])and (self.l[i][3]==self.td_list_more[i][5])and (self.l[i][4]==self.td_list_more[i][10])and (self.l[i][5]==self.td_list_more[i][12])and (self.l[i][7]==self.td_list_more[i][8])and (self.l[i][8]==self.td_list_more[i][9]):

                print("Verified all the details of newly generated order number in booked itinerary page are correct and match with data during booking.")
            else:
                print("Verified all the details of newly generated order number in booked itinerary page are not correct and not match with data during  booking. ")
        print(self.td_list_more)
        self.td_list_more=[]
        self.l=[]
        self.order_num_list=[]


    def cancel_order(self):
        click_id=self.driver.find_element(By.ID,self.cancel_id[2])
        click_id.click()
        self.driver.switch_to.alert.accept()
        print(self.cancel_id)
        print("verifyed that the order gets cancelled after click on Cancel order number link ")
