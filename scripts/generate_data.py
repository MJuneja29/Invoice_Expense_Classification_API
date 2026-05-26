import csv
import random
import os

random.seed(42)

def generate_category_data(vendors, actions, items, count=100):
    data = set()
    while len(data) < count:
        v = random.choice(vendors)
        a = random.choice(actions)
        i = random.choice(items)
        
        # Structure the sentence
        if random.random() < 0.2:
            desc = f"{a} {i}".capitalize()
        else:
            desc = f"{v} {a} {i}"
        
        # Add random invoice/billing terminology occasionally
        rand_term = random.random()
        if rand_term < 0.15:
            desc += f" - Invoice #{random.randint(1000, 99999)}"
        elif rand_term < 0.30:
            desc += f" [Bill ID: {random.randint(100, 999)}]"
        elif rand_term < 0.40:
            desc += f" - Payment for {random.choice(['Q1', 'Q2', 'Q3', 'Q4', 'FY24', 'Oct', 'Nov'])}"
            
        data.add(desc)
    return list(data)

logistics_data = generate_category_data(
    vendors=["Blue Dart", "FedEx", "DHL", "UPS", "Maersk", "XPO Logistics", "C.H. Robinson", "Expeditors", "Kuehne+Nagel", "DB Schenker", "Local Courier", "Freight Forwarders Inc.", "Global Transit"],
    actions=["courier charges for", "international shipment payment:", "express shipping for", "freight services for", "delivery van rental -", "transport of", "customs duty and handling for", "cargo transport for", "overnight shipping:", "import shipping fees for", "export documentation and", "last mile delivery of", "air freight charges -", "sea freight container -", "freight forwarding charges for", "customs clearance payment:"],
    items=["warehouse delivery", "new inventory", "Q3 supplies", "raw materials", "urgent supplies", "customer returns", "legal documents", "heavy machinery", "bulk transport", "pallet delivery", "cold chain logistics", "trade show booth", "regional distribution", "dispatch services"],
    count=110
)

office_data = generate_category_data(
    vendors=["Staples", "Office Depot", "Amazon Business", "Uline", "W.B. Mason", "Local Stationer", "IKEA Business", "OfficeMax"],
    actions=["procurement of", "purchase for", "restock from", "order of", "monthly supply of", "bulk purchase of", "replacement of", "supplies:", "office stationery procurement -"],
    items=["printer toner and A4 sheets", "stationery for new employees", "whiteboard markers and sticky notes", "office chairs and ergonomic desks", "coffee machine beans and pantry supplies", "notepads, pens, and paper clips", "staplers and office organizers", "binding machine and plastic combs", "envelopes and packaging tape", "filing cabinets and manila folders", "printer ink cartridges", "water cooler jugs", "cleaning supplies for pantry", "shredder maintenance oil", "corporate branded notebooks", "first aid kit replenishment", "laminating pouches", "business cards"],
    count=110
)

cloud_data = generate_category_data(
    vendors=["AWS", "Google Cloud", "Microsoft Azure", "DigitalOcean", "Heroku", "Vercel", "Cloudflare", "GitHub", "Slack", "Atlassian", "Zoom", "Datadog", "MongoDB", "Twilio", "Stripe", "Kubernetes", "Snowflake"],
    actions=["EC2 monthly infrastructure billing", "SaaS subscription renewal for", "enterprise licenses for", "monthly subscription:", "Pro workspace billing", "user licenses for", "video conferencing fee", "team subscription for", "droplet hosting charges", "monitoring and APM invoice", "database hosting", "frontend hosting and bandwidth", "payment gateway API fees", "SMS and communication API", "CDN and security services", "Kubernetes hosting invoice", "cloud storage bill", "serverless functions usage"],
    items=["Q1", "Q2", "Q3", "Q4", "annual contract", "monthly billing cycle", "overage charges", "base plan", "premium tier", "developer seats", "admin accounts", "production environment", "staging environment"],
    count=110
)

utilities_data = generate_category_data(
    vendors=["City Power", "National Grid", "ConEdison", "Pacific Gas", "Local Water Authority", "Verizon Enterprise", "AT&T Business", "Comcast Business", "Waste Management Inc.", "HVAC Services LLC"],
    actions=["commercial power bill", "internet service provider bill", "municipal taxes and", "power usage for", "landline charges", "gas bill for", "garbage collection fee", "fiber optic internet connection", "diesel fuel expense for", "utility fee for", "wastewater treatment charges", "mobile plan for", "power consumption:", "alarm system monitoring", "pest control services", "industrial power consumption bill", "electricity board invoice"],
    items=["office cafeteria", "main building", "warehouse", "data center", "sales team", "parking lot", "executive floor", "branch office", "security lighting", "cooling towers", "heating system"],
    count=110
)

travel_data = generate_category_data(
    vendors=["Uber", "Lyft", "Delta Airlines", "United Airlines", "Marriott", "Hilton", "Airbnb", "Hertz", "Enterprise Rent-A-Car", "Amtrak", "Expedia Corporate", "Concur", "Southwest"],
    actions=["business travel reimbursement", "flight tickets for", "hotel accommodation for", "airport taxi transfer for", "corporate rental car expense", "train tickets for", "per diem meal allowance", "conference registration and", "visa processing fees for", "travel insurance for", "toll booth and highway charges", "parking fees at", "in-flight Wi-Fi expense", "business class upgrade for", "public transit passes for", "gasoline reimbursement for", "airfare reimbursement for"],
    items=["client meeting in NY", "executive team", "Q1 sales conference", "regional office visit", "overseas assignment", "marketing event", "remote team offsite", "trade show", "annual corporate retreat", "site inspection", "VIP clients", "board meeting"],
    count=110
)

inventory_data = generate_category_data(
    vendors=["Global Steel", "TechComponents Inc", "Packaging Corp", "Industrial Spares", "Wholesale Fabrics", "AgriSupply", "Chemicals Direct", "BuildMat LLC", "AutoParts Wholesale", "ElectroBulk", "National Distributors"],
    actions=["purchase order for", "bulk order of", "wholesale stock from", "import from", "batch order of", "procurement of", "warehouse stock replenishment:", "inventory restock:"],
    items=["raw material steel", "electronic components for assembly", "packaging boxes and bubble wrap", "spare parts for machinery", "wholesale clothing stock", "finished goods", "barcode labels", "wooden pallets", "safety gear and PPE", "lumber and building materials", "chemical solvents", "microchips and semiconductors", "cotton fabric rolls", "glass bottles", "automotive parts", "plastic resin pellets", "industrial lubricants", "fasteners, nuts, and bolts"],
    count=110
)

# Combine and save
all_data = []
for category, data in [("Logistics", logistics_data), ("Office Supplies", office_data), ("Cloud/Software", cloud_data), ("Utilities", utilities_data), ("Travel", travel_data), ("Inventory", inventory_data)]:
    for desc in data:
        all_data.append([desc, category])

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, 'data')
os.makedirs(data_dir, exist_ok=True)

data_file = os.path.join(data_dir, 'invoices.csv')
with open(data_file, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['text', 'category'])
    random.shuffle(all_data)
    writer.writerows(all_data)

print(f"Generated {len(all_data)} diverse invoice descriptions.")
