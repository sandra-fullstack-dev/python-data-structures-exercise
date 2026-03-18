claims = [
{"claim_id":"CLM001","amount":4500},
{"claim_id":"CLM002","amount":12000}
]
    
for claim in claims:
      print(claim["claim_id"])

if claim["amount"] >=10000 :
 print(claim["amount"])

amount = 500

if amount > 600:
    print("High value")
else:    print("Low value")

numbers = [10, 20, 30, 40, 50]
numbers.append(60)
print(numbers)
numbers.insert(2, 5)
print(numbers)
numbers.pop(2)
print(numbers)
numbers.extend([70])
print(numbers)
numbers.sort()
print("sorted values:", numbers)

if claim["amount"] >= 0:
    print("Invalid claim amount")

# policy = ("POL001","Alice","AUTO",1200)

# policy_id, holder, product, premium = policy
# print("Policy ID:", policy_id)
# print("Holder:", holder)
# print("Product:", product)
# print("Premium:", premium)

policy_records = [
("POL001","Alice Smith","AUTO","2026-01-01","ACTIVE",1200),
("POL002","Bob Lee","HOME","2025-07-01","EXPIRED",850),
("POL003","Jane Doe","AUTO","2024-03-20","ACTIVE",950),
("POL004","Mike Chan","LIFE","2023-06-15","PENDING",1500),
("POL005","Sara Kim","AUTO","2026-02-01","ACTIVE",1100)
]
for record in policy_records:
    print(record[0])   # policy_id
    print(record[1])   # holder_name
    print(record[2])   # product


for policy_id, holder_name, product, eff_date, status, premium in policy_records:
    print("Policy ID:", policy_id)
    print("Holder Name:", holder_name)
    print("Product:", product)
    print("Effective Date:", eff_date)
    print("Status:", status)
    print("Premium:", premium)
    print("---")
    
    for policy_id, holder_name, product, eff_date, status, premium in policy_records:
     if status == "ACTIVE":
        print(policy_id, holder_name, product, premium)

#sets
ids = {"CLM001","CLM002","CLM003"}     
ids.add("CLM004")
print(ids)

#Dictionaries
policy_premiums = {
"POL001":1200,
"POL002":850
}
# policy_premiums["POL003"] = 950
# print(policy_premiums)
print(policy_premiums["POL001"])

numbers = [1,2,3,4]

squares = [n*n for n in numbers]
print(squares)

# Final important concepts your professor is testing
# Operation	Meaning
# A - B	items in A not in B
# A & B	common items
# `A	B`
# A ^ B	mismatch
# issubset()	all items contained
# add()	add element
# discard()	remove safely
# update()	add multiple
nums = [1, 2, 3, 4, 5, 2]
def has_duplicates(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False
result = has_duplicates(nums)
if result:
    print("Duplicates found.")  
else:    print("No duplicates found.")
