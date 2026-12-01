import os
import time

from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait

email_conta = "kimcarvalho@test.com"
senha_conta = "password6121"
url = "https://appbrewery.github.io/gym/"

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

user_data_dir = os.path.join (os.getcwd( ), "chrome_profile")
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://appbrewery.github.io/gym/")


# Log in
driver.find_element(By.CLASS_NAME, value="Home_heroButton__3eeI3").click()
driver.find_element(By.ID, value="email-input").send_keys(email_conta)
driver.find_element(By.ID, value="password-input").send_keys(senha_conta)
driver.find_element(By.ID, value="submit-button").click()

wait = WebDriverWait(driver, 2)
wait.until(lambda driver: driver.find_element(By.ID, value='book-button-spin-2026-12-01-1800'))

def retry(func, retries=7, description=None):
    for i in range(retries):
        print(f"Trying {description}. Attempt: {i + 1}")
        try:
            return func()
        except TimeoutException:
            if i == retries - 1:
                raise
            time.sleep(1)


def login():
    login_btn = wait.until(ec.element_to_be_clickable((By.ID, "login-button")))
    login_btn.click()

    email_input = wait.until(ec.presence_of_element_located((By.ID, "email-input")))
    email_input.clear()
    email_input.send_keys(email_conta)

    password_input = driver.find_element(By.ID, "password-input")
    password_input.clear()
    password_input.send_keys(senha_conta)

    submit_btn = driver.find_element(By.ID, "submit-button")
    submit_btn.click()

    wait.until(ec.presence_of_element_located((By.ID,"schedule-page")))

# Function to book a class 
def book_class(booking_button):
    booking_button.click()
    # Wait for button state to change - will time out if booking failed
    wait.until(lambda d: booking_button.text == "Booked")

# Put the entire login flow into the retry-wrapper
retry(login, description="login")

# Achando todas as classes desses "cards"
class_cards = driver.find_elements(By.CSS_SELECTOR, "div[id^='class-card-']")
classes_booked = 0
waitlists_joined = 0
already_booked_waitlisted = 0

processed_classes = []

for card in class_cards:
    # Pegando o titulo do dia do parente do grupo 
    day_group = card.find_element(By.XPATH, value="./ancestor::div[contains(@id,'day-group-')]")
    day_title = day_group.find_element(By.TAG_NAME, "h2").text

    if "Tue" in day_title and "Thu" in day_title:
        time_text = card.find_element(By.CSS_SELECTOR, "p[id^='class-time-']").text
        if "6:00 PM" in time_text:
            # Pegando o nome da classe
            class_name = card.find_element(By.CSS_SELECTOR, "h3[id^='class-name-']").text
            # Acha o butão e aperta ele
            button = card.find_element(By.CSS_SELECTOR, "button[id^='book-button-']")
            class_info = f"{class_name} on {day_title}"

            if button.text == "Booked":
                already_booked_waitlisted += 1
                print(f"✓ Already booked: {class_name} on {day_title}")
                # Add detailed class info
                processed_classes.append(f"[Booked] {class_info}")
            elif button.text == "Waitlisted":
                already_booked_waitlisted += 1
                print(f"✓ Already on waitlist: {class_name} on {day_title}")
                # Detail
                processed_classes.append(f"[Waitlisted] {class_info}")
            elif button.text == "Book Class":
                # Book the class
                button.click()
                classes_booked += 1
                print(f"✓ Successfully booked: {class_name} on {day_title}")
                # Detail
                processed_classes.append(f"[New Booking] {class_info}")
                time.sleep(0.5)
            elif button.text == "Join Waitlist":
                # Join waitlist if class is full
                button.click()
                waitlists_joined += 1
                print(f"✓ Joined waitlist for: {class_name} on {day_title}")
                # Detail
                processed_classes.append(f"[New Waitlist] {class_info}")
                time.sleep(0.5)
            break

total_operations = classes_booked + waitlists_joined + already_booked_waitlisted

print(f"\n--- Total Tuesday/Thursday 6pm classes: {total_operations} ----")
print("\n--- VERIFYING ON MY BOOKINGS PAGE ---")

# Function to navigate to my bookings
def get_my_bookings():
    my_bookings_link = wait.until(ec.element_to_be_clickable((By.ID, "my-bookings-link")))
    my_bookings_link.click()
    # Wait for page to load - will time out if navigation failed
    wait.until(ec.presence_of_element_located((By.ID, "my-bookings-page")))

    cards = driver.find_elements(By.CSS_SELECTOR, "div[id*='card-']")

    # Ensure we actually found cards - if empty, the page might not have loaded
    if not cards:
        raise TimeoutException("No booking cards found - page may not have loaded")
    return cards

# Put navigation to the Bookings page and get cards in the retry wrapper
all_cards = retry(get_my_bookings, description="Get my bookings")

verified_count = 0

for card in all_cards:
    try:
        when_paragraph = card.find_element(By.XPATH, ".//p[strong[text()='When:']]")
        when_text = when_paragraph.text

        if ("Tue" in when_text or "Thu" in when_text) and "6:00 PM" in when_text:
            class_name = card.find_element(By.TAG_NAME, "h3").text
            print(f"✓ Verified: {class_name}")
            verified_count += 1
    except NoSuchElementException:
        # Skip if no "When:" text found (not a booking card)
        pass

print("\n--- VERIFICATION RESULT ---")
print(f"Expected: {total_operations} bookings")
print(f"Found: {verified_count} bookings")

if total_operations == verified_count:
    print("✅ SUCCESS: All bookings verified!")
else:
    print(f"❌ MISMATCH: Missing {total_operations - verified_count} bookings")