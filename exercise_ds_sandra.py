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


# Q1.8 [3pts] - count() + remove() - Audit and clean invalid claims

# Count claims with amount <= 0
invalid_count = 0
for claim in claims:
    if claim["amount"] <= 0:
        invalid_count += 1

print("Invalid claims found:", invalid_count)

# Length before removal
length_before = len(claims)

# Find and remove CLM006
for claim in claims:
    if claim["claim_id"] == "CLM006":
        claims.remove(claim)
        break

# Length after removal
length_after = len(claims)

print("Length before removal:", length_before)
print("Length after removal:", length_after)

# SECTION 2 - Tuples
from ast import Dict
from collections import namedtuple
# Define PolicyRecord namedtuple - 6 fields
PolicyRecord = namedtuple("PolicyRecord", ["policy_id","holder_name","product","eff_date","status","premium"])
# Convert all 5 tuples using PolicyRecord(*row)
typed_policies = [PolicyRecord(*row) for row in policy_records]

# Print .policy_id and .premium of first record
print(typed_policies[0].policy_id)
print(typed_policies[0].premium)

# Q2.2 — Tuple Unpacking
# Loop using tuple unpacking

for policy_id, holder_name, product, eff_date, status, premium in policy_records:
    if status == "ACTIVE":
        print(f"[{policy_id}] {holder_name} | {product} | Premium: ${premium:,.2f} | Valid from: {eff_date}")

# Q2.3 – Tuple as dictionary key       

# Build coverage_cache dictionary
coverage_cache = {}

for policy_id, holder_name, product, eff_date, status, premium in policy_records:
    coverage_cache[(policy_id, eff_date)] = premium

# Look up premium for ("POL003","2024-03-20")
print(coverage_cache[("POL003","2024-03-20")]) 

# Q2.4 - Immutability - Handle and work around it
# Part A - Attempt to modify a tuple (should raise error)
try:
    policy_records[3][4] = "RENEWED"
except TypeError as e:
    print(type(e), e)

#Part B – Create a new tuple with updated status
old_t = policy_records[3]

updated_record = old_t[:4] + ("RENEWED",) + old_t[5:]

print(updated_record)

#SECTION 3 - Sets (15 points | 4 tasks)

# Part A - difference
unprocessed = source_claim_ids - processed_claim_ids

print("Unprocessed claims:", unprocessed)
print(len(unprocessed))

# Part B - intersection
reconciled = source_claim_ids & processed_claim_ids

print("Reconciled claims:", reconciled)

reconciliation_rate = (len(reconciled) / len(source_claim_ids)) * 100
print(f"Reconciliation Rate: {reconciliation_rate:.2f}%")

# Q3.2 – Union & Symmetric Difference
# Part A - union
all_claim_ids = source_claim_ids | processed_claim_ids

print("All claim IDs:", sorted(all_claim_ids))

# Part B - symmetric difference
discrepancies = source_claim_ids ^ processed_claim_ids

print("Discrepancies:", discrepancies)

# These represent claims that exist in only one system:
# either missing from processing OR extra unexpected records

#Q3.3 – issubset / issuperset validation

output_ids = {"CLM001","CLM002","CLM003","CLM004","CLM005","CLM006","CLM008"}
if source_claim_ids.issubset(output_ids):
    print("PASS: All source IDs were processed")
else:
    print("FAIL: Some source IDs missing in output")

#Check 2 – Any unexpected IDs?
if output_ids.issubset(source_claim_ids):
    print("PASS: No unexpected IDs produced")
else:
    print("FAIL: Pipeline produced unexpected IDs")

# Q3.4 – add / discard / update
# 1. add() - CLM006 processed
processed_claim_ids.add("CLM006")


# 2. discard() - remove non-existent ID safely
print("Length before:", len(processed_claim_ids))

processed_claim_ids.discard("CLM_GHOST")

print("Length after:", len(processed_claim_ids))


# 3. update() - new batch arrived
processed_claim_ids.update({"CLM009","CLM010"})

print("Final processed set:", processed_claim_ids)

#SECTION 4 - Dictionaries (20 points | 6 tasks)

#Q4.1 — get() : Standardize raw status codes
raw_statuses = ["OPN","CLO","PND","DNI","WDN","CLD","XYZ"]
for code in raw_statuses:
    standardized = status_map.get(code, "UNKNOWN")
    print(f"Raw: {code} -> Standardized: {standardized}")

#Q4.2 — update(), items(), values()
new_assignments = {
"ADJ005":["CLM_BATCH2_001","CLM_BATCH2_002"],
"ADJ001":["CLM001","CLM003","CLM008","CLM009"]
}

# Part A - update adjuster_workload
adjuster_workload.update(new_assignments)


# Part B - print adjuster and claim count
for adj, claims_list in adjuster_workload.items():
    print(f"{adj}: {len(claims_list)} claims")


# Part C - sum policy premiums
total_premium = sum(policy_premiums.values())
print("Total premium:", total_premium)

# Q4.3 — pop() : Remove inactive adjuster
removed_adj = adjuster_workload.pop("ADJ004")

print("Removed data:", removed_adj)

print("ADJ004 in adjuster_workload?", "ADJ004" in adjuster_workload)

#Q4.4 — setdefault() : Group claims by type
claims_by_type = {}

for claim in claims:
    claims_by_type.setdefault(claim["type"], []).append(claim["claim_id"])

# Print result
for claim_type, ids in claims_by_type.items():
    print(claim_type, ids)

#Q4.5 — Counter and defaultdict
from collections import Counter, defaultdict
type_counter = Counter()

for claim in claims:
    type_counter[claim["type"]] += 1

print(type_counter.most_common())
#Part B
claims_by_status = defaultdict(list)

for claim in claims:
    claims_by_status[claim["status"]].append(claim["claim_id"])

for status, ids in claims_by_status.items():
    print(status, len(ids))

#Q4.6 — Nested dictionary (Policy → claim summary)
policy_claims_index = {}

for claim in claims:
    pid = claim["policy_id"]
    amount = claim["amount"]

    if pid not in policy_claims_index:
        policy_claims_index[pid] = {"count":0, "total_amount":0.0}

    policy_claims_index[pid]["count"] += 1
    policy_claims_index[pid]["total_amount"] += amount


# Print result
for pid, data in policy_claims_index.items():
    print(f"{pid}: {data['count']} claims, ${data['total_amount']:,.2f} total")

#SECTION 5 - Comprehensions (15 points | 4 tasks)

high_value_open = [c for c in claims if c["status"] == "OPEN" and c["amount"] >= 3000]

for c in high_value_open:
    print(c["claim_id"], c["amount"])

#BONUS — Generator + sum

total_amount = sum(c["amount"] for c in claims if c["status"] == "OPEN" and c["amount"] >= 3000)

print(total_amount)

# Generator uses less memory because it produces values one at a time,
# while a list comprehension stores all results in memory.

#Q5.2 — Dictionary comprehension
amount_lookup = {c["claim_id"]: c["amount"] for c in claims}

print(amount_lookup.get("CLM004"))

#Q5.3 — Set comprehension
open_policy_ids = {c["policy_id"] for c in claims if c["status"] == "OPEN"}

print(open_policy_ids)

print("POL003" in open_policy_ids)

#Q5.4 — Transform comprehension (standardize status)

standardized_claims = [{**c, "status": status_map.get(c["status"], c["status"])} for c in claims]
for i in range(3):
    print(claims[i]["status"], "->", standardized_claims[i]["status"])

#SECTION 6 - Integrated Challenge (15 points)

# Sample claims list
claims = [
    {"claim_id": "CLM001", "policy_id": "POL001", "type": "AUTO", "amount": 5000, "status": "OPEN", "days_open": 10},
    {"claim_id": "CLM002", "policy_id": "POL002", "type": "HOME", "amount": 7200, "status": "CLOSED", "days_open": 20},
    {"claim_id": "CLM003", "policy_id": "POL003", "type": "LIFE", "amount": 15000, "status": "OPEN", "days_open": 15},
    {"claim_id": "CLM004", "policy_id": "POL001", "type": "LIFE", "amount": 28000, "status": "PENDING", "days_open": 40},
    {"claim_id": "CLM005", "policy_id": "POL004", "type": "HOME", "amount": 6000, "status": "OPEN", "days_open": 30},
    {"claim_id": "CLM006", "policy_id": "POL005", "type": "AUTO", "amount": 0, "status": "CLOSED", "days_open": 25},
    {"claim_id": "CLM007", "policy_id": "POL003", "type": "AUTO", "amount": 5500, "status": "OPEN", "days_open": 50},
    {"claim_id": "CLM008", "policy_id": "POL002", "type": "LIFE", "amount": 9200, "status": "PENDING", "days_open": 40},
]

def generate_claims_report(claims):
    """
    Produce a summary report from a list of claim dicts.
    Must use: list method, tuple, set, dict method, comprehension.
    """
    report = {}
    
    # 1. total_claims
    report['total_claims'] = len(claims)
    
    # 2. total_exposure
    report['total_exposure'] = sum(c['amount'] for c in claims)
    
    # 3. open_exposure <-- use a comprehension
    report['open_exposure'] = sum([c['amount'] for c in claims if c['status'] == 'OPEN'])
    
    # 4. by_status <-- dict method used: setdefault
    by_status = {}
    for c in claims:
        by_status.setdefault(c['status'], 0)
        by_status[c['status']] += 1
    report['by_status'] = by_status
    
    # 5. by_type <-- dict method used: get
    by_type = {}
    for c in claims:
        by_type[c['type']] = by_type.get(c['type'], 0) + c['amount']
    report['by_type'] = by_type
    
    # 6. top_3_claims <-- use sorted() and a list method (append)
    sorted_claims = sorted(claims, key=lambda x: x['amount'], reverse=True)
    top_3 = []
    for c in sorted_claims[:3]:
        top_3.append({c['claim_id']: c['amount']})
    report['top_3_claims'] = top_3
    
    # 7. invalid_claims <-- list comprehension
    report['invalid_claims'] = [c['claim_id'] for c in claims if c['amount'] <= 0]
    
    # 8. unique_policies <-- set comprehension
    report['unique_policies'] = {c['policy_id'] for c in claims}
    
    # 9. avg_days_open <-- round to 2dp
    total_days = sum(c['days_open'] for c in claims)
    report['avg_days_open'] = round(total_days / len(claims), 2)
    
    # 10. status_breakdown <-- MUST be a tuple
    open_count = sum(1 for c in claims if c['status'] == 'OPEN')
    closed_count = sum(1 for c in claims if c['status'] == 'CLOSED')
    pending_count = sum(1 for c in claims if c['status'] == 'PENDING')
    report['status_breakdown'] = (open_count, closed_count, pending_count)
    
    return report

# -- Run it --
report = generate_claims_report(claims)

for key, value in report.items():
    print(f"{key:<20}: {value}")