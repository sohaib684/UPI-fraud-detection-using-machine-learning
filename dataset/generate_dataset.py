from faker import Faker
import pandas as pd
import random

fake = Faker()

num_rows = 1000

data = {
    'amount': [round(random.uniform(10, 1000), 2) for _ in range(num_rows)],
    'upi': [fake.uuid4() for _ in range(num_rows)],
    'transaction_id': [fake.uuid4() for _ in range(num_rows)],
    'transaction_status': [random.choice(['Success', 'Failure', 'Pending']) for _ in range(num_rows)],
    'transaction': [1 if random.random() > 0.5 else 0 for _ in range(num_rows)],  # Encoding Fraud as 1 and Success as 0
    'currency_code': ['INR' for _ in range(num_rows)],  
    'phone_number': [fake.phone_number() for _ in range(num_rows)],
    'upi_pin': [fake.random_number(4, True) for _ in range(num_rows)],
    'username': [fake.user_name() for _ in range(num_rows)],
    'email_id': [fake.email() for _ in range(num_rows)],
    'payment_process': [fake.random_element(['UPI Id', 'UPI Scanner']) for _ in range(num_rows)],  # Fixed typo here
    'location': [fake.city() for _ in range(num_rows)]
}

df = pd.DataFrame(data)

df.to_csv('generated_dataset.csv', index=False)
