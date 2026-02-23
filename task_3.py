import re

user_number = input('Введіть ваш номер телефону: ')

def normalize_phone(phone_number):

    cleaned_phone = re.sub(r'[^\d+]', '', phone_number,)
    
    if cleaned_phone.startswith('+380'):
        return cleaned_phone
        
    elif cleaned_phone.startswith('380'):
        return '+' + cleaned_phone
        
    else:
        if cleaned_phone.startswith('+'):
            cleaned_phone = cleaned_phone[1:]
            
        return '+38' + cleaned_phone

raw_numbers = []
raw_numbers.append(user_number)

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]

print(f"Нормалізовані номери телефонів для SMS-розсилки: {sanitized_numbers}")
