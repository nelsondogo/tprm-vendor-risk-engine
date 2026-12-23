#1. INVENTORY AND VARIABLE INITIALIZATION

#load the primary GRC test inventory
risk_scores = [0, "8", 6, -2, 10, 3, 8, 0, 12, 5, 2, 9, True]



#Dynamically calculate total inventory size
total_inventory = len(risk_scores)

#initialize assessment status counters
incomplete_count = 0
invalid_count = 0
valid_count = 0

#initialize risk classification counters
low_count = 0
medium_count = 0
high_count = 0
critical_count = 0

#initialize valid score accumulator
total_valid_score = 0

#initialize highest and lowest score placeholders
highest_score = None
lowest_score = None

#initialize critical risk escalation flag
escalation_required = False


#2. ASSESSMENT VALIDATION

for score in risk_scores:
    #Gate 1: reject non-integers and Booleans
    if isinstance(score, bool) or not isinstance(score, int):
        invalid_count += 1
        continue

    #Gate 2: Identify incomplete assessments (score of 0)
    if score == 0:
        incomplete_count += 1
        continue

    #Gate 3: Reject scores outside the valid numerical range (1 - 10)
    if score < 1 or score > 10:
        invalid_count += 1
        continue

    #Assessment passed all 3 gates
    valid_count += 1

    #3. RISK CLASSIFICATION
    if score <= 3:
        low_count += 1
    elif score <= 6:
        medium_count += 1
    elif score <= 9:
        high_count += 1
    else:
        critical_count += 1

    #4. UPDATE STATISTICS AND ESCALATION

    # Establish or update highest valid score
    if highest_score is None or score > highest_score:
        highest_score = score

    #Establish or update lowest valid score
    if lowest_score is None or score < lowest_score:
        lowest_score = score

    #Accumulate valid risk scores
    total_valid_score += score

    #Determine whether escalation is required
    if score == 10:
        escalation_required = True

#5. CALCULATE FINAL STATISTICS

if valid_count > 0:
    average_score = total_valid_score / valid_count
    display_average = f"{average_score:.2f}"
    display_highest = highest_score
    display_lowest = lowest_score
else:
    average_score = None
    display_average = "N/A"
    display_highest = "N/A"
    display_lowest = "N/A"


#6. PERFORM DATA RECONCILIATION

inventory_reconciled = (incomplete_count + invalid_count + valid_count) == total_inventory
classification_reconciled = (low_count + medium_count + high_count + critical_count) == valid_count
reconciliation_passed = inventory_reconciled and classification_reconciled

data_integrity_status = "PASSED" if reconciliation_passed else "FAILED"

#7. GENERATE MANAGEMENT REPORT

print("=" * 40)
print("     VENDOR RISK MANAGEMENT REPORT")
print("=" * 40)

print("\nASSESSMENT OVERVIEW")
print("-" * 40)
print(f"{'Total Inventory:':<26}{total_inventory:>6}")
print(f"{'Valid Assessments:':<26}{valid_count:>6}")
print(f"{'Incomplete Assessments:':<26}{incomplete_count:>6}")
print(f"{'Invalid Assessments:':<26}{invalid_count:>6}")

if total_inventory == 0:
    print("Vendor inventory is empty.")
elif valid_count == 0:
    print("No valid assessments available for risk scoring")

print("\nRISK CLASSIFICATION")
print("-" * 40)
print(f"{'Low Risk (1-3):':<26}{low_count:>6}")
print(f"{'Medium Risk (4-6):':<26}{medium_count:>6}")
print(f"{'High Risk (7-9):':<26}{high_count:>6}")
print(f"{'Critical Risk (10):':<26}{critical_count:>6}")

print("\nRISK STATISTICS")
print("-" * 40)
print(f"{'Total Valid Score:':<26}{total_valid_score:>6}")
print(f"{'Average Risk Score:':<26}{display_average:>6}")
print(f"{'Highest Valid Score:':<26}{display_highest:>6}")
print(f"{'Lowest Valid Score:':<26}{display_lowest:>6}")

print("\nESCALATION STATUS")
print("-" * 40)
if escalation_required:
    print("Critical Risk Identified!")
    print("Management escalation required.")
elif valid_count == 0:
    print("Escalation status cannot be determined.")
    print("No valid assessments available.")
else:
    print("No critical risk identified among valid assessments.")

print("\nDATA INTEGRITY")
print("-" * 40)
print(f"Inventory reconciled: {inventory_reconciled}")
print(f"Classification reconciled: {classification_reconciled}")
print(f"Reconciliation passed: {reconciliation_passed}")
print(f"Data Integrity status: {data_integrity_status}")

if not reconciliation_passed:
    print("WARNING: Data reconciliation failed.")
    print("Report results are unverified.")
    print("Investigate discrepancies before relying on this report.")

print("\n" + "=" * 40)
print("        END OF REPORT")
print("=" * 40)











  

