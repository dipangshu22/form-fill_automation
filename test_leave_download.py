from playwright.sync_api import sync_playwright
import os

def test_leave_application():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        context = browser.new_context(
            accept_downloads=True
        )

        page = context.new_page()


        # Open your HTML file
        page.goto("https://form-automation-six.vercel.app/")
        # Change path if needed


        # Fill Template
        page.select_option("#template", "professional")


        # Fill Name
        page.fill("#name", "Dipangshu Borah")


        # Fill Application To
        page.fill("#to", "HR Manager")


        # Fill Leave Date
        page.fill("#leaveDate", "10 March 2026")


        # Fill Reason
        page.fill("#reason", "Medical appointment and rest.")


        # Click Download and capture file
        with page.expect_download() as download_info:
            page.click("button")

        download = download_info.value


        # Save file
        download.save_as("Leave_Application.txt")

        print("Download Complete")


        browser.close()



test_leave_application()