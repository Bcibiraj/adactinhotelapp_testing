import  pytest

from pages.login_page import  LoginPage
from pages.search_hotel_page import SearchHotelPage
from pages.search_hotel_display_page import SearchHotelDisplayPage
from pages.book_now_page import Book_Now_Page
from pages.booked_itinerary import Booked_Itinerary
from utils.excel_reader import get_test_data

test_data=get_test_data(r"E:\software\final_project_pytest\Hotel_Automation1\Data\hotel_automation_test_data.xlsx",'Sheet1')
print(test_data)

@pytest.mark.parametrize("url,username,password,location,hotel,room_type,room_nos,checkin_date,checkout_date,adult_room,child_room,first_name,last_name,billing_add,credit_card_no,credit_card_type,expiry_date_month,expiry_date_year,vv_number,title",test_data)
def test_search_hotels(driver,url,username,password,location,hotel,room_type,room_nos,checkin_date,checkout_date,adult_room,child_room,first_name,last_name,billing_add,credit_card_no,credit_card_type,expiry_date_month,expiry_date_year,vv_number,title):
    driver.get(url)

    if hasattr(checkin_date,"strftime"):
        checkin_date=checkin_date.strftime("%d/%m/%Y")
    if hasattr(checkout_date,"strftime"):
        checkout_date=checkout_date.strftime("%d/%m/%Y")
    # ------------------------------------first loop---------------------------------------------------------
    #------------login page-------------
    login=LoginPage(driver)
    login.login(username,password)
    #-----------search page--------------
    search_page=SearchHotelPage(driver)
    #---------verify_title_search_hotel-------
    search_page.verify_title_search_hotel()

    search_page.search_hotel(location,hotel,room_type,room_nos,checkin_date,checkout_date,adult_room,child_room)
    #---------display page-------------------
    # ---------verify_title_select_hotel-------------------
    search_page.verify_title_select_hotel()

    display_page=SearchHotelDisplayPage(driver)
    display_page.display_hotel_location(location)
    display_page.display_hotel_check_in_out(checkin_date,checkout_date)
    display_page.display_hotel_no_room(room_nos)
    display_page.display_room_type(room_type)
    display_page.display_verify_price_continue(room_nos)
    #---------------book now page-------------------
    book_now_page=Book_Now_Page(driver)
    # ---------verify_title_book_a_hotel-------------------
    display_page.verify_title_book_a_hotel()
    book_now_page.book_now_details(first_name,last_name,billing_add,credit_card_no,credit_card_type,expiry_date_month,expiry_date_year,vv_number)

    book_now_page.verify_order_num_generated()
    # ---------verify_title_booking_confermation-------------------
    display_page.verify_title_booking_confermation()
    booked_itinerary = Booked_Itinerary(driver)
    booked_itinerary.my_itinerary_click()
    book_now_page.search_verify()
    #----------cancel order--------------------------
    book_now_page.cancel_order()
    book_now_page.book_now_button(title)

    #------------------------------------second loop---------------------------------------------------------
    driver.get(url)
    # ------------login page-------------
    login.login(username, password)
    # -----------search page--------------
    search_page.search_hotel(location, hotel, room_type, room_nos, checkin_date, checkout_date, adult_room, child_room)
    book_now_page.select_hotel_detail()
    # ---------display page-------------------
    display_page.display_hotel_location(location)
    display_page.display_hotel_check_in_out(checkin_date, checkout_date)
    display_page.display_hotel_no_room(room_nos)
    display_page.display_room_type(room_type)
    display_page.display_verify_price_continue(room_nos)
    # ---------------book now page-------------------
    book_now_page.book_hotel_page_detail()
    book_now_page.final_billed_price_verify()
    book_now_page.book_now_details(first_name, last_name, billing_add, credit_card_no, credit_card_type, expiry_date_month, expiry_date_year, vv_number)
    book_now_page.verify_order_num_generated()

    booked_itinerary=Booked_Itinerary(driver)
    booked_itinerary.my_itinerary_click()
    book_now_page.search_verify()
    book_now_page.book_now_button(title)




