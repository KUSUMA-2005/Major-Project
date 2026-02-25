import os
import random
import json
from faker import Faker
from datetime import datetime

fake = Faker()

# -------------------------------
# CATEGORY DEFINITIONS
# -------------------------------
FIELD_CATEGORIES = {
    "PII": ["name", "email", "phone", "address", "dob"],
    "SENSITIVE_PII": ["aadhaar", "pan", "passport_number"],
    "FINANCIAL": ["card_number", "cvv", "bank_account"],
    "PHI": ["diagnosis", "medical_history"],
    "AUTH": ["password", "otp", "api_key"],
    "NON_SENSITIVE": ["product_id", "order_id", "order_amount"]
}

# -------------------------------
# FIELD VALUE GENERATOR
# -------------------------------
def generate_field_value(field_name):
    if field_name == "name":
        return fake.name()

    elif field_name == "email":
        return fake.email()

    elif field_name == "phone":
        return fake.phone_number()

    elif field_name == "address":
        return fake.address()

    elif field_name == "dob":
        return str(fake.date_of_birth())

    elif field_name == "aadhaar":
        return f"{random.randint(1000,9999)}-{random.randint(1000,9999)}-{random.randint(1000,9999)}"

    elif field_name == "pan":
        return fake.bothify(text='?????#####')

    elif field_name == "passport_number":
        return fake.bothify(text='??######')

    elif field_name == "card_number":
        return fake.credit_card_number()

    elif field_name == "cvv":
        return str(random.randint(100,999))

    elif field_name == "bank_account":
        return fake.bban()

    elif field_name == "diagnosis":
        return random.choice(["Diabetes", "Asthma", "Hypertension"])

    elif field_name == "medical_history":
        return "Patient has chronic illness."

    elif field_name == "password":
        return fake.password()

    elif field_name == "otp":
        return str(random.randint(100000,999999))

    elif field_name == "api_key":
        return fake.uuid4()

    elif field_name == "product_id":
        return f"PRD_{random.randint(100,999)}"

    elif field_name == "order_id":
        return f"ORD_{random.randint(1000,9999)}"

    elif field_name == "order_amount":
        return random.randint(100,10000)

    else:
        return "N/A"


# -------------------------------
# TRANSACTION GENERATOR
# -------------------------------
def generate_transaction(transaction_id):
    transaction = {
        "transaction_id": f"TXN_{transaction_id}",
        "timestamp": datetime.utcnow().isoformat(),
        "payload": {},
        "labels": {}
    }

    # Flatten all fields
    all_fields = sum(FIELD_CATEGORIES.values(), [])

    # Randomly select 5–10 fields per transaction
    selected_fields = random.sample(all_fields, random.randint(5, 10))

    for field in selected_fields:
        value = generate_field_value(field)
        transaction["payload"][field] = value

        # Assign label
        for category, fields in FIELD_CATEGORIES.items():
            if field in fields:
                transaction["labels"][field] = category
                break

    return transaction


# -------------------------------
# MAIN EXECUTION
# -------------------------------
if __name__ == "__main__":

    print("Generating dataset...")

    dataset = []

    for i in range(1000):
        dataset.append(generate_transaction(i))

    # Ensure directory exists
    output_dir = "data/raw_json"
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "compliance_dataset.json")

    with open(output_path, "w") as f:
        json.dump(dataset, f, indent=4)

    print("Dataset generated successfully!")
    print(f"File saved at: {output_path}")
    print(f"Total transactions created: {len(dataset)}")