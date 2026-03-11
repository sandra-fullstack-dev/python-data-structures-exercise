# ================================================================

# STARTER DATA - paste at top of file, do not modify

# ================================================================


# -- LISTS --

claims = [

{"claim_id":"CLM001","policy_id":"POL001","amount":4500.00, "status":"OPEN", "type":"AUTO","days_open":12},

{"claim_id":"CLM002","policy_id":"POL002","amount":12000.00,"status":"CLOSED", "type":"HOME","days_open":45},

{"claim_id":"CLM003","policy_id":"POL001","amount":750.00, "status":"OPEN", "type":"AUTO","days_open":3},

{"claim_id":"CLM004","policy_id":"POL003","amount":28000.00,"status":"PENDING","type":"LIFE","days_open":90},

{"claim_id":"CLM005","policy_id":"POL002","amount":1200.00, "status":"OPEN", "type":"HOME","days_open":7},

{"claim_id":"CLM006","policy_id":"POL004","amount":-50.00, "status":"OPEN", "type":"AUTO","days_open":1},

{"claim_id":"CLM007","policy_id":"POL003","amount":5500.00, "status":"CLOSED", "type":"LIFE","days_open":60},

{"claim_id":"CLM008","policy_id":"POL005","amount":9200.00, "status":"PENDING","type":"AUTO","days_open":22}
]


premiums = [1200, 850, 2400, 500, 1800, 950, 3200, 750, 1100, 2900]


# -- TUPLES -- Index: 0=policy_id 1=holder_name 2=product 3=eff_date 4=status 5=premium

policy_records = [

("POL001","Alice Smith", "AUTO","2026-01-01","ACTIVE", 1200.00),

("POL002","Bob Johnson", "HOME","2025-06-15","ACTIVE", 850.00),

("POL003","Carol White", "LIFE","2024-03-20","ACTIVE", 2400.00),

("POL004","David Brown", "AUTO","2023-11-01","EXPIRED", 500.00),

("POL005","Eve Martinez", "AUTO","2026-02-28","ACTIVE", 1800.00),

]


# -- SETS --

source_claim_ids = {"CLM001","CLM002","CLM003","CLM004","CLM005","CLM006","CLM008","CLM009"}

processed_claim_ids = {"CLM001","CLM002","CLM003","CLM007","CLM010"}

valid_statuses = {"OPEN","CLOSED","PENDING","DENIED","WITHDRAWN"}

valid_types = {"AUTO","HOME","LIFE","HEALTH","TRAVEL"}


# -- DICTIONARIES --

status_map = {"OPN":"OPEN","CLO":"CLOSED","CLD":"CLOSED","PND":"PENDING","DNI":"DENIED","WDN":"WITHDRAWN"}


adjuster_workload = {

"ADJ001":["CLM001","CLM003","CLM008"],

"ADJ002":["CLM002","CLM005"],

"ADJ003":["CLM004","CLM007"],

"ADJ004":[],

}


policy_premiums = {"POL001":1200.00,"POL002":850.00,"POL003":2400.00,"POL004":500.00,"POL005":1800.00}

# Q1.1 append()

new_claim = {
"claim_id":"CLM009",
"policy_id":"POL005",
"amount":3300.00,
"status":"OPEN",
"type":"HOME",
"days_open":5
}

claims.append(new_claim)

print("Length of claims list =", len(claims))


# Q1.2 insert()

priority_claim = {
"claim_id":"CLM_PRIORITY",
"policy_id":"POL003",
"amount":28000.00,
"status":"PENDING",
"type":"LIFE",
"days_open":91
}

claims.insert(0, priority_claim)

print(claims[0]["claim_id"])

# Q1.3 sort()

claims.sort(key=lambda x: x["amount"])

for c in claims[:3]:
    print(c["claim_id"], c["amount"])

# Q1.4 sorted()

aged_claims = sorted(claims, key=lambda x: x["days_open"], reverse=True)

for c in aged_claims:
    print(c["claim_id"], c["days_open"])

# Q1.5 pop()

removed_claim = claims.pop()

print("Removed:", removed_claim["claim_id"])
print("New length:", len(claims))  

# Q1.6 extend()

batch_2 = [
{"claim_id":"CLM_BATCH2_001","policy_id":"POL006","amount":6700.00,"status":"OPEN","type":"AUTO","days_open":9},
{"claim_id":"CLM_BATCH2_002","policy_id":"POL007","amount":320.00,"status":"CLOSED","type":"HOME","days_open":30},
]

claims.extend(batch_2)

# find index
for i, c in enumerate(claims):
    if c["claim_id"] == "CLM_BATCH2_001":
        print("Index =", i)

# a) First 3
print(claims[:3])

# b) Last 2
print(claims[-2:])

# c) Every other
print(claims[0::2])

# d) Reversed
print(claims[::-1])

# Count claims with amount <= 0

count_invalid = sum(1 for c in claims if c["amount"] <= 0)

print("Invalid claims:", count_invalid)

length_before = len(claims)

# remove CLM006
for c in claims:
    if c["claim_id"] == "CLM006":
        claims.remove(c)
        break

length_after = len(claims)

print("Length before:", length_before)
print("Length after:", length_after)

