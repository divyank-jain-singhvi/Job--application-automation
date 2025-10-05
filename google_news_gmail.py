import poplib
from email import parser
from pyexpat.errors import messages

# https://www.riverbankcomputing.com/static/Docs/PyQt6/

pop_host='pop.gmail.com'
pop_user= ''
password=''

mail=poplib.POP3_SSL(pop_host)
mail.user(pop_user)
mail.pass_(password)

total_messages=len(mail.list()[1])
print(f"Total emails: {total_messages}")
sender=''

for i in range(total_messages, 0, -1):
    response, lines, octets = mail.retr(i)
    msg_content = b'\r\n'.join(lines).decode('utf-8')
    msg = parser.Parser().parsestr(msg_content)
    if msg['From'] == sender:
        print("Found email from:", sender)
        print("Subject:", msg['Subject'])
        print("Date:", msg['Date'])
        print("Body", msg[])

# Close connection
mail.quit()