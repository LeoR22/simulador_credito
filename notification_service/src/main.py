import asyncio
import json
import smtplib
from email.mime.text import MIMEText
from redis_adapter import psub
from metrics import notification_counter

MAILHOG_HOST = 'mailhog'
MAILHOG_PORT = 1025

async def reader():
    async with psub as p:
        await p.subscribe('credit_result')
        while True:
            message = await p.get_message(ignore_subscribe_messages=True)
            await asyncio.sleep(0)
            if message:
                notification_counter.inc()
                data = json.loads(message['data'])
                email = data['email']
                query_day = data.get('query_day')
                balance = data['balance']
                accumulated_interest = data['accumulated_interest']
                history = data['history']

                # Formato mejOR visibilidad
                history_str = '\n'.join([
                    f"  - Día {item['day']}: A intereses ${int(round(item['to_interest'])):,} COP, A capital ${int(round(item['to_capital'])):,} COP"
                    for item in history
                ])

                body = (
                    f"Credit State on Day {'--' if query_day is None else query_day}:\n"
                    f"- Saldo de capital restante: ${int(round(balance)):,} COP\n"
                    f"- Intereses acumulados: ${int(round(accumulated_interest)):,} COP\n"
                    f"- Historial de aplicación de pagos:\n{history_str}"
                )


                msg = MIMEText(body)
                msg['Subject'] = 'Credit Simulator Result'
                msg['From'] = 'simulator@example.com'
                msg['To'] = email
                with smtplib.SMTP(MAILHOG_HOST, MAILHOG_PORT) as server:
                    server.sendmail(msg['From'], [email], msg.as_string())

if __name__ == '__main__':
    asyncio.run(reader())