import smtplib
import ssl
import threading
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk
from datetime import datetime

class BulkEmailSender:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Bulk Email Sender - AI Training Alert")
        self.root.geometry("800x700")
        self.root.configure(bg="#f0f0f0")
        
        # Email recipients from your list
        self.recipients = [
            "akshantdhiman@gmail.com",
            "isharma60334@gmail.com", 
            "mandeepsinghthakur514@gmail.com",
            "rohitthakur9817206155@gmail.com",
            "garg17216@gmail.com",
            "Kumarshashank2117@gmail.com",
            "chandeladarsh03@gmail.com",
            "udaythakur9.sep@gmail.com",
            "rtrahulthakur897@gmail.com",
            "Hraghwanshi483@gmail.com",
            "rashitdhatwalia45@gmail.com",
            "csaksham366@gmail.com",
            "ashishsoni197223@gmail.com",
            "anchalthakurr2006@gmail.com",
            "mehakthakur1983@gmail.com",
            "kalsivinay2000@gmail.com",
            "ruchibhatiyabhatiya@gmail.com",
            "ayushnegi1120@gmail.com"
        ]
        
        self.setup_gui()
        
    def setup_gui(self):
        # Title
        title_label = tk.Label(self.root, text="AI Training Program - Attendance Alert Sender", 
                              font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#333")
        title_label.pack(pady=10)
        
        # Main frame
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        # SMTP Configuration Frame
        smtp_frame = tk.LabelFrame(main_frame, text="SMTP Configuration", 
                                  font=("Arial", 12, "bold"), bg="#f0f0f0")
        smtp_frame.pack(fill="x", pady=5)
        
        # SMTP Server
        tk.Label(smtp_frame, text="SMTP Server:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.smtp_entry = tk.Entry(smtp_frame, width=30)
        self.smtp_entry.grid(row=0, column=1, padx=5, pady=5)
        self.smtp_entry.insert(0, "smtp.gmail.com")
        
        # Port
        tk.Label(smtp_frame, text="Port:", bg="#f0f0f0").grid(row=0, column=2, sticky="w", padx=5, pady=5)
        self.port_entry = tk.Entry(smtp_frame, width=10)
        self.port_entry.grid(row=0, column=3, padx=5, pady=5)
        self.port_entry.insert(0, "587")
        
        # Sender Email
        tk.Label(smtp_frame, text="Sender Email:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.sender_entry = tk.Entry(smtp_frame, width=30)
        self.sender_entry.grid(row=1, column=1, padx=5, pady=5)
        self.sender_entry.insert(0, "tusharsainivpn0@gmail.com")
        
        # App Password
        tk.Label(smtp_frame, text="App Password:", bg="#f0f0f0").grid(row=1, column=2, sticky="w", padx=5, pady=5)
        self.password_entry = tk.Entry(smtp_frame, width=20, show="*")
        self.password_entry.grid(row=1, column=3, padx=5, pady=5)
        self.password_entry.insert(0, "app code")
        
        # Email Content Frame
        content_frame = tk.LabelFrame(main_frame, text="Email Content", 
                                     font=("Arial", 12, "bold"), bg="#f0f0f0")
        content_frame.pack(fill="both", expand=True, pady=5)
        
        # Subject
        tk.Label(content_frame, text="Subject:", bg="#f0f0f0").pack(anchor="w", padx=5, pady=2)
        self.subject_entry = tk.Entry(content_frame, width=80)
        self.subject_entry.pack(fill="x", padx=5, pady=2)
        self.subject_entry.insert(0, "Mandatory Notice: Certification Eligibility Alert - 45-Day AI Training Program")
        
        # Body
        tk.Label(content_frame, text="Email Body:", bg="#f0f0f0").pack(anchor="w", padx=5, pady=(10,2))
        self.body_text = scrolledtext.ScrolledText(content_frame, height=12, width=80)
        self.body_text.pack(fill="both", expand=True, padx=5, pady=2)
        
        # Pre-fill with your message
        email_body = """Dear Student,

This is to formally notify you that your attendance in the 45-Day Artificial Intelligence Training Program (SkillNet Learning LLP in collaboration with CPUH) has fallen below the mandatory 50% requirement.

Key Points:
• Current Attendance Status: Below threshold
• Certification Impact: Eligibility at risk

Required Actions:

Immediate attendance improvement in all remaining sessions

No further exceptions will be granted without prior-approved medical documentation

Strict compliance expected moving forward

Note: This is your final notification regarding attendance shortfall. Failure to meet requirements will result in automatic disqualification from certification.

For official correspondence only:
📧 tusharsainivpn0@gmail.com
📞 +91 85718 74373 (Business Hours: 9AM-6PM)

Tushar Saini
AI Trainer | SkillNet Learning LLP"""
        
        self.body_text.insert("1.0", email_body)
        
        # Recipients Frame
        recipients_frame = tk.LabelFrame(main_frame, text="Recipients", 
                                       font=("Arial", 12, "bold"), bg="#f0f0f0")
        recipients_frame.pack(fill="x", pady=5)
        
        tk.Label(recipients_frame, text=f"Total Recipients: {len(self.recipients)}", 
                font=("Arial", 10), bg="#f0f0f0").pack(anchor="w", padx=5, pady=2)
        
        # Recipients list (scrollable)
        self.recipients_text = scrolledtext.ScrolledText(recipients_frame, height=6, width=80)
        self.recipients_text.pack(fill="x", padx=5, pady=2)
        self.recipients_text.insert("1.0", "\n".join(self.recipients))
        
        # Progress Frame
        progress_frame = tk.Frame(main_frame, bg="#f0f0f0")
        progress_frame.pack(fill="x", pady=5)
        
        self.progress = ttk.Progressbar(progress_frame, mode='determinate')
        self.progress.pack(fill="x", pady=2)
        
        self.status_label = tk.Label(progress_frame, text="Ready to send emails", 
                                   bg="#f0f0f0", fg="green")
        self.status_label.pack(anchor="w", pady=2)
        
        # Buttons Frame
        buttons_frame = tk.Frame(main_frame, bg="#f0f0f0")
        buttons_frame.pack(fill="x", pady=10)
        
        self.send_button = tk.Button(buttons_frame, text="Send Emails", 
                                   command=self.start_sending, bg="#4CAF50", fg="white",
                                   font=("Arial", 12, "bold"), relief="raised")
        self.send_button.pack(side="left", padx=5)
        
        self.test_button = tk.Button(buttons_frame, text="Send Test Email", 
                                   command=self.send_test_email, bg="#2196F3", fg="white",
                                   font=("Arial", 12, "bold"), relief="raised")
        self.test_button.pack(side="left", padx=5)
        
        self.clear_button = tk.Button(buttons_frame, text="Clear Log", 
                                    command=self.clear_log, bg="#FF9800", fg="white",
                                    font=("Arial", 12, "bold"), relief="raised")
        self.clear_button.pack(side="left", padx=5)
        
        # Log Frame
        log_frame = tk.LabelFrame(main_frame, text="Sending Log", 
                                 font=("Arial", 12, "bold"), bg="#f0f0f0")
        log_frame.pack(fill="both", expand=True, pady=5)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=8, width=80, bg="#1e1e1e", fg="#00ff00")
        self.log_text.pack(fill="both", expand=True, padx=5, pady=2)
    
    def log_message(self, message):
        """Add message to log with timestamp"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update()
    
    def clear_log(self):
        """Clear the log"""
        self.log_text.delete(1.0, tk.END)
    
    def send_test_email(self):
        """Send test email to sender's email"""
        sender_email = self.sender_entry.get()
        self.log_message("Sending test email...")
        
        try:
            success = self.send_single_email(sender_email, sender_email, "Test Email", 
                                           "This is a test email from your bulk email sender.")
            if success:
                self.log_message("✅ Test email sent successfully!")
                messagebox.showinfo("Success", "Test email sent successfully!")
            else:
                self.log_message("❌ Test email failed!")
        except Exception as e:
            self.log_message(f"❌ Test email error: {str(e)}")
    
    def send_single_email(self, sender, recipient, subject, body):
        """Send a single email"""
        try:
            smtp_server = self.smtp_entry.get()
            port = int(self.port_entry.get())
            password = self.password_entry.get()
            
            # Create message
            msg = MIMEMultipart()
            msg["From"] = sender
            msg["To"] = recipient
            msg["Subject"] = subject
            msg.attach(MIMEText(body, "plain"))
            
            # Create SSL context
            context = ssl.create_default_context()
            
            # Connect and send
            with smtplib.SMTP(smtp_server, port) as server:
                server.starttls(context=context)
                server.login(sender, password)
                server.sendmail(sender, recipient, msg.as_string())
            
            return True
            
        except Exception as e:
            self.log_message(f"❌ Error sending to {recipient}: {str(e)}")
            return False
    
    def start_sending(self):
        """Start sending emails in a separate thread"""
        self.send_button.config(state="disabled")
        thread = threading.Thread(target=self.send_bulk_emails)
        thread.daemon = True
        thread.start()
    
    def send_bulk_emails(self):
        """Send emails to all recipients"""
        try:
            sender_email = self.sender_entry.get()
            subject = self.subject_entry.get()
            body = self.body_text.get("1.0", tk.END).strip()
            recipients_text = self.recipients_text.get("1.0", tk.END).strip()
            recipients = [email.strip() for email in recipients_text.splitlines() if email.strip()]
            
            if not all([sender_email, subject, body, recipients]):
                messagebox.showerror("Error", "Please fill all fields")
                self.send_button.config(state="normal")
                return
            
            total_emails = len(recipients)
            self.progress['maximum'] = total_emails
            successful = 0
            failed = 0
            
            self.log_message(f"🚀 Starting bulk email send to {total_emails} recipients...")
            self.status_label.config(text=f"Sending... 0/{total_emails}")
            
            for i, recipient in enumerate(recipients):
                self.log_message(f"📧 Sending to: {recipient}")
                
                success = self.send_single_email(sender_email, recipient, subject, body)
                
                if success:
                    successful += 1
                    self.log_message(f"✅ Sent successfully to: {recipient}")
                else:
                    failed += 1
                    self.log_message(f"❌ Failed to send to: {recipient}")
                
                # Update progress
                self.progress['value'] = i + 1
                self.status_label.config(text=f"Sending... {i+1}/{total_emails} (✅{successful} ❌{failed})")
                self.root.update()
            
            # Final status
            self.log_message(f"📊 SUMMARY: {successful} successful, {failed} failed out of {total_emails} total")
            self.status_label.config(text=f"Complete: {successful} sent, {failed} failed", fg="blue")
            
            messagebox.showinfo("Complete", 
                              f"Email sending complete!\n\nSuccessful: {successful}\nFailed: {failed}\nTotal: {total_emails}")
            
        except Exception as e:
            self.log_message(f"❌ Critical error: {str(e)}")
            messagebox.showerror("Error", f"Critical error: {str(e)}")
        
        finally:
            self.send_button.config(state="normal")
    
    def run(self):
        """Run the application"""
        self.root.mainloop()

if __name__ == "__main__":
    app = BulkEmailSender()
    app.run()



