from prometheus_client import Counter

notification_counter = Counter('notifications_total', 'Total notifications sent')