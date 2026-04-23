import requests 
import csv 
import smtplib 
import schedule 
import time 
from bs4 import BeautifulSoup 
from email.mime.text import MIMEText 
  
  
# ------------------------------- 
# STEP 1: SCRAPE DATA FROM WEBSITE 
# ------------------------------- 
def scrape_books(): 
    print("Scraping data...") 
  
    url = "https://books.toscrape.com" 
    response = requests.get(url) 
  
    soup = BeautifulSoup(response.text, "html.parser") 
  
    books = [] 
  
    # Loop through each book 
    for article in soup.find_all("article", class_="product_pod"): 
        title = article.h3.a["title"] 
        price = article.find("p", class_="price_color").text 
  
        books.append({ 
            "title": title, 
            "price": price 
        }) 
  
    print(f"Scraped {len(books)} books") 
    return books 
  
# ------------------------------- 
# STEP 2: SAVE DATA TO CSV 
# ------------------------------- 
def save_to_csv(books): 
    print("Saving to CSV...") 
  
    with open("books.csv", "w", newline="", encoding="utf-8") as file: 
        writer = csv.DictWriter(file, fieldnames=["title", "price"]) 
  
        writer.writeheader() 
        writer.writerows(books) 
  
    print("CSV file saved successfully!") 
  
  
# ------------------------------- 
# STEP 3: SEND EMAIL 
# ------------------------------- 
def send_email(books): 
    print("Sending email...") 
  
    sender = "fatimatabassum743@gmail.com" 
    receiver = "kodezacademy@gmail.com" 
    app_password = "gauv ndil zpov wafn" 
  
    # Create email content 
    top_books = books[:5] 
  
    message = "Top 5 Books Today:\n\n" 
    for book in top_books: 
        message += f"{book['title']} - {book['price']}\n" 
  
    msg = MIMEText(message) 
    msg["Subject"] = "Daily Book Report" 
    msg["From"] = sender 
    msg["To"] = receiver 
  
    # Send email 
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server: 
        server.login(sender, app_password) 
        server.send_message(msg) 
  
    print("Email sent successfully!") 
  
  
# ------------------------------- 
# STEP 4: MAIN JOB FUNCTION 
# ------------------------------- 
def job(): 
    print("\nRunning automation job...") 
  
    books = scrape_books() 
    save_to_csv(books) 
    send_email(books) 
print("Job completed!\n") 
# ------------------------------- 
# STEP 5: SCHEDULER 
# ------------------------------- 
schedule.every().day.at("21:26").do(job) 
# Run once immediately (for testing) 
job() 
# Keep program running 
while True: 
     schedule.run_pending() 
     time.sleep(1)