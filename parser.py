import mailbox
import re
from bs4 import BeautifulSoup
import email
from email.header import decode_header

def decode_str(s):
    if not s:
        return ""
    try:
        parts = decode_header(s)
        decoded_string = ""
        for part, encoding in parts:
            if isinstance(part, bytes):
                try:
                    decoded_string += part.decode(encoding or "utf-8", errors="ignore")
                except Exception:
                    decoded_string += part.decode("utf-8", errors="ignore")
            else:
                decoded_string += part
        return decoded_string
    except Exception:
        return str(s)

def extract_body(message):
    body = ""
    if message.is_multipart():
        for part in message.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get("Content-Disposition"))
            if "attachment" not in content_disposition:
                try:
                    part_body = part.get_payload(decode=True)
                    if part_body:
                        if content_type == "text/html":
                            soup = BeautifulSoup(part_body, "html.parser")
                            body += soup.get_text(separator=" ", strip=True) + "\n"
                        elif content_type == "text/plain":
                            body += part_body.decode(errors="ignore") + "\n"
                except Exception:
                    pass
    else:
        try:
            part_body = message.get_payload(decode=True)
            if part_body:
                content_type = message.get_content_type()
                if content_type == "text/html":
                    soup = BeautifulSoup(part_body, "html.parser")
                    body = soup.get_text(separator=" ", strip=True)
                else:
                    body = part_body.decode(errors="ignore")
        except Exception:
            pass
    return body

def parse_mbox(file_path):
    mbox = mailbox.mbox(file_path)
    results = []
    
    # Precise regex patterns based on the Starred.mbox content
    patterns = [
        r"Erişim Tarihi:\s*(.*?)(?=\s*tarihine kadar)", # Karadeniz Holding
        r"Bu adımı\s*(.*?)\s*tarih ve saatine kadar çözmeni bekliyoruz", # İş Bankası
        r"Please complete the assessment by\s*([A-Za-z]+\s*\d{1,2},\s*\d{4}[^\.]*)", # Trendyol
        r"Sınavı\s*(.*?)\s*tarihine kadar tamamlamanı", # Yapı Kredi
        r"Linkin son geçerlilik tarihi:\s*(\d{1,2}\s*[A-Za-zçÇğĞöÖşŞüÜıİ]+\s*\d{4}\s*\d{2}:\d{2})", # Entek
        r"you have until\s*(.*?)\s*to complete", # TestGorilla
        r"complete the interview by\s*([0-9\.]+(?:\s*\(.*?\))?)", # Ono Beko
        r"(\d{1,2}\s+[A-Za-zÇçĞğIıİiÖöŞşÜü]+(?:\s+[A-Za-zÇçĞğIıİiÖöŞşÜü]+)?,?\s*saat\s*\d{2}:\d{2})'a kadar", # Turkcell GNÇYTNK
        r"(?:son erişim\s*.*?|en geç\s*)(\d{1,2}\s+[A-Za-zÇçĞğIıİiÖöŞşÜü]+(?:\s+[A-Za-zÇçĞğIıİiÖöŞşÜü]+)?\s*(?:günü)?\s*(?:saat)?\s*\d{2}[\.,:]\d{2})", # Koç Sistem / Ono
    ]
    
    for message in mbox:
        subject = decode_str(message['subject'])
        sender = decode_str(message['from'])
        
        company = sender
        company_match = re.search(r'^(.*?)\s*<', sender)
        if company_match:
            company = company_match.group(1).replace('"', '').strip()
            
        body = extract_body(message)
        
        deadline = "No deadline found"
        # Let's clean up some body text to ensure spaces are normal
        clean_body = re.sub(r'\s+', ' ', body)
        
        for pattern in patterns:
            match = re.search(pattern, clean_body, re.IGNORECASE)
            if match:
                deadline = match.group(1).strip()
                break
                
        results.append({
            "sender": sender,
            "company": company,
            "subject": subject,
            "deadline": deadline,
            "body_preview": clean_body[:1500] if deadline == "No deadline found" else ""
        })
        
    return results
