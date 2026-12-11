
import re
import csv
import time
from collections import deque
from urllib.parse import urljoin, urlparse, urldefrag

from selenium import webdriver
from selenium.webdriver.common.by import By

website_url = "https://dir.indiamart.com/"

# Email pattern
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

driver = webdriver.Chrome()

visited_pages = set()
found_emails = set()

# Queue of pages to visit
pages_to_visit = deque([website_url])

# Maximum number of pages to crawl
MAX_PAGES = 50

try:
    while pages_to_visit and len(visited_pages) < MAX_PAGES:

        current_url = pages_to_visit.popleft()

        if current_url in visited_pages:
            continue

        try:
            print("Visiting:", current_url)

            driver.get(current_url)
            time.sleep(2)

            visited_pages.add(current_url)

            # Get complete HTML source
            page_source = driver.page_source

            # Extract email addresses from HTML
            emails = re.findall(email_pattern, page_source)

            for email in emails:
                found_emails.add(email.lower())

            # Extract mailto email addresses
            mailto_links = driver.find_elements(
                By.XPATH, "//a[starts-with(@href, 'mailto:')]"
            )

            for link in mailto_links:
                email = link.get_attribute("href").replace(
                    "mailto:", ""
                ).split("?")[0]

                if re.fullmatch(email_pattern, email):
                    found_emails.add(email.lower())

            # Find all internal links
            links = driver.find_elements(By.TAG_NAME, "a")

            for link in links:
                href = link.get_attribute("href")

                if not href:
                    continue

                full_url = urldefrag(
                    urljoin(current_url, href)
                )[0]

                parsed_url = urlparse(full_url)

                # Only crawl pages from the same domain
                if (
                    parsed_url.scheme in ("http", "https")
                    and parsed_url.netloc == urlparse(website_url).netloc
                    and full_url not in visited_pages
                    and full_url not in pages_to_visit
                ):
                    pages_to_visit.append(full_url)

        except Exception as e:
            print("Error:", current_url, e)

    # Save emails to CSV
    with open("found_emails.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow(["Email Address"])

        for email in sorted(found_emails):
            writer.writerow([email])

    print("\nCrawling completed!")
    print("Pages visited:", len(visited_pages))
    print("Emails found:", len(found_emails))

    for email in sorted(found_emails):
        print(email)

finally:
    driver.quit()
