import random

def get_numbers_ticket(min_num, max_num, quantity):
    if min_num < 1 or max_num > 1000 or min_num >= max_num or quantity < 1 or quantity > (max_num - min_num + 1):
        return []
    random_numbers = random.sample(range(min_num, max_num + 1), quantity)
    return sorted(random_numbers)


lottery_numbers = get_numbers_ticket(1, 100, 6)
print("Your lottery ticket numbers:", lottery_numbers)
