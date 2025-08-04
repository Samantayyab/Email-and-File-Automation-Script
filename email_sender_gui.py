import smtplib
import tkinter as tk
from email.mime.text import MIMEText

# Function to send email
def send_email():
    sender_email = "samankhalid5@gmail.com"
    app_password = "yuyp xwsw bjiq ahte"

    receiver = receiver_entry.get()
    subject = subject_entry.get()
    message_body = message_text.get("1.0", tk.END)

    msg = MIMEText(message_body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, app_password)
            server.send_message(msg)
        result_label.config(text="✅ Email sent successfully!")
    except Exception as e:
        result_label.config(text=f"❌ Error: {e}")

# GUI Setup
window = tk.Tk()
window.title("Email Sender")

tk.Label(window, text="To:").pack()
receiver_entry = tk.Entry(window, width=50)
receiver_entry.pack()

tk.Label(window, text="Subject:").pack()
subject_entry = tk.Entry(window, width=50)
subject_entry.pack()

tk.Label(window, text="Message:").pack()
message_text = tk.Text(window, height=10, width=50)
message_text.pack()

tk.Button(window, text="Send Email", command=send_email).pack(pady=10)
result_label = tk.Label(window, text="")
result_label.pack()

window.mainloop()

