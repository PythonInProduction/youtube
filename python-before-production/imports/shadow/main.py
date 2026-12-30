from email.message import EmailMessage

if __name__ == "__main__":
    message = EmailMessage()
    message["Subject"] = "disk full"
    print(message["Subject"])
