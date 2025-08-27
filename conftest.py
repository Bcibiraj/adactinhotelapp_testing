import pytest
from selenium import webdriver
#------------------------Cross-Browser Testing-----------------------------------------------------
def pytest_addoption(parser):
    parser.addoption("--browser",action="store",default="chrome",help="chrome or firefox  or edge")


@pytest.fixture
def driver(request):
    browser = request.config.getoption('--browser')

    if browser.lower()== 'chrome':
        driver=webdriver.Chrome()

    elif browser.lower()== 'edge':
        driver=webdriver.Edge()

    elif browser.lower()== 'firefox':
        driver=webdriver.Firefox()

    else:
        raise ValueError('this website are not accepted')

    driver.maximize_window()
    yield driver
    driver.quit()




# driver=webdriver.Chrome()
# driver.maximize_window()
# yield driver
# driver.quit()

'''
chatgpt:https://chatgpt.com/share/68a1a3d0-9d08-8003-be39-532a87012654
Good question 👍

Let’s break it down:

### 🔹 Parallel Testing in Selenium

* **Parallel testing** means running multiple test cases **at the same time** instead of one after another.
* Example: Instead of running 100 test cases sequentially (which takes long), you can run 10 test cases on 10 different machines/browsers at once → saves a lot of time.

---

### 🔹 Selenium Grid

* **Selenium Grid** is a part of Selenium that allows **parallel execution** across different:

  * Machines (distributed testing)
  * Browsers (Chrome, Firefox, Edge, Safari…)
  * Operating Systems (Windows, Linux, macOS)
* It has two main components:

  1. **Hub** → Central server that receives test requests.
  2. **Nodes** → Machines (or browser instances) where the tests actually run.

---

### 🔹 How They Connect

* **Selenium Grid = Infrastructure** for running tests in parallel.
* **Parallel Testing = Approach** where you configure your framework (TestNG, JUnit, Pytest, etc.) to run multiple tests simultaneously.
* Together: Selenium Grid provides the **distributed environment**, and your test framework triggers **parallel execution**.

---

✅ Example Flow:

1. You write tests in Java/Python (Selenium WebDriver).
2. Configure **TestNG** (Java) or **Pytest-xdist** (Python) for parallel execution.
3. Set up **Selenium Grid** (Hub + Nodes).
4. When you run tests → Grid distributes them across nodes → Tests run in parallel.

---

👉 So, to answer simply:
**Parallel testing is the practice of running tests simultaneously. Selenium Grid is the tool that makes it possible across multiple machines/browsers.**

Do you want me to show you a **TestNG + Grid parallel execution example** in code?
'''