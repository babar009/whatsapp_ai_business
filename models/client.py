from datetime import datetime

def client_schema(name, phone, business_name):
    return {
        "name": name,
        "phone": phone,
        "business_name": business_name,
        "created_at": datetime.utcnow(),
        "active": True
    }
