import math
from typing import Dict

class CalculateCreditStateUseCase:
    def execute(self, data: Dict) -> Dict:
        initial_capital = data['initial_capital']
        rates = data['rates']
        query_day = data['query_day']

        # Mejora: Zip days y amounts, filtro <= query_day, sort por day
        payments = [(day, amt) for day, amt in zip(data['payment_days'], data['payment_amounts']) if day <= query_day]
        payments.sort(key=lambda x: x[0])
        payment_days = [p[0] for p in payments]
        payment_amounts = [p[1] for p in payments]

        daily_rates = [(1 + r) ** (1 / 30.0) - 1 for r in rates]
        def get_month(day: int) -> int:
            if day <= 30: return 0
            elif day <= 60: return 1
            else: return 2

        rate_changes = [31, 61]
        events = sorted(set([0] + payment_days + [d for d in rate_changes if d <= query_day] + [query_day]))

        current_capital = initial_capital
        current_accrued = 0.0
        history = []
        current_day = 0

        for next_day in events[1:]:
            num_days = next_day - current_day
            if num_days > 0:
                month = get_month(current_day + 1)
                daily_r = daily_rates[month]
                factor = math.pow(1 + daily_r, num_days)
                interest_added = current_capital * (factor - 1)
                current_accrued += interest_added

            if next_day in payment_days:
                idx = payment_days.index(next_day)
                payment = payment_amounts[idx]
                to_interest = min(payment, current_accrued)
                to_capital = payment - to_interest
                current_accrued -= to_interest
                current_capital -= to_capital
                history.append({'day': next_day, 'to_interest': to_interest, 'to_capital': to_capital})

            current_day = next_day

        return {
            'balance': current_capital,
            'accumulated_interest': current_accrued,
            'history': history
        }