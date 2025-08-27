# from selenium import webdriver
# from utils.excel_reader import get_test_data
# from pages.search_hotel_page import SearchHotelPage
# import  time
#
# data=get_test_data(r"E:\software\final_project_pytest\Hotel_Automation1\Data\hotel_automation_test_data.xlsx",'Sheet1')
# print(data)
#
# driver=webdriver.Chrome()
# driver.get(r"http://adactinhotelapp.com/SearchHotel.php")
# driver.maximize_window()
# time.sleep(20)
# driver.implicitly_wait(30)
# driver.get_screenshot_as_file("before.jpeg")
#
# SearchHotelPage=SearchHotelPage(driver)
# SearchHotelPage.search_hotel(data[0][3],data[0][4],data[0][5],data[0][6],data[0][7],data[0][8],data[0][9],data[0][10])
# driver.get_screenshot_as_file("after.jpeg")