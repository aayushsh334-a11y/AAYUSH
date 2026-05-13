#items=[3,5,7,9,11,13]
#removed_item=items.pop(4)
#items.insert(1,removed_item)
#items.append(removed_item)
#print(f"Modified list:{items}")

first_set={23,42,65,57,78,83,29}
second_set={57,83,29,67,73,43,48}
a=first_set.intersection(second_set)
if a:
    first_set.difference(second_set)
    print(f"a:{a}")
else:
    print("no common elements")
    
first_set = {27, 43, 34}
second_set = {34, 93, 22, 27, 43, 53, 48}

if first_set.issubset(second_set):
    first_set.clear()
    print("First set was subset, now cleared:", first_set)
elif first_set.issuperset(second_set):
    second_set.clear()
    print("First set was superset, cleared second set:", second_set)
else:
    print("No subset/superset relationship")
    
month = {"jan": 47, "feb": 52, "march": 47, "April": 44, "may": 52, 
         "june": 53, "july": 54, "aug": 44, "sept": 54}
unique_values = list(set(month.values()))

print(f"Original dictionary: {month}")
print(f"Unique values list: {unique_values}")

sample_list = [87, 45, 41, 65, 94, 41, 99, 94]

unique_tuple = tuple(set(sample_list))

min_value = min(unique_tuple)
max_value = max(unique_tuple)

print(f"Original list: {sample_list}")
print(f"Tuple without duplicates: {unique_tuple}")
print(f"Minimum value: {min_value}")
print(f"Maximum value: {max_value}")

club_a = {"ram", "hari", "shyam"}
club_b = {"ram", "gita", "hari"}

common_members = club_a.intersection(club_b)

if common_members:
    print(f"Following members exist in both groups: {common_members}")
else:
    print("No overlapping members found between groups")
    
required_tasks = {"Email", "Report", "Meeting"}
completed_tasks = {"Email", "Report"}
if required_tasks.issubset(completed_tasks):
    print("All tasks done")
else:
    pending_tasks = required_tasks - completed_tasks
    print(f"Some tasks pending: {pending_tasks}")
    
students={
    "aayush shrestha":"aayush334@gmail.com",
    "shubodh":"subodh12@.com",
    "shila":"shilaakijawani@.com",
}
a=input("Enter your name")
if a in students:
    print(f"Email{students[a]}")
else:
    print("contact not found")
    
shopping_list = {"Milk", "Bread", "Eggs"}
bought = {"Bread", "Eggs"}
pending = shopping_list - bought
print(f"Still need to buy: {pending}" if pending else "All done!")

class_list = {"ram", "sita", "laxman"}
new_student = input("Enter student name: ").lower()

if new_student in class_list:
    print("Already present")
else:
    class_list.add(new_student)
    print("Added successfully!")
    print(class_list)
    
votes=["blue","red","blue","green","blue"]
blue_count=votes.count("blue")
if blue_count >=3:
    print("blue wins")
else:
    print("blue did not win")
    
grades = {"ram": 92, "sita": 88}
student_name = input("Enter student name: ").lower()

if student_name in grades:
    print(f"Grade for {student_name}: {grades[student_name]}")
else:
    print(f"Grade for {student_name} is not available")
    
applicant = {"name": "Priya", "skills": ["Java", "SQL"], "experience_years": 1}
required_skills = {"python", "java"}

has_skill = any(skill.lower() in required_skills for skill in applicant["skills"])
print("priya qualifies" if (has_skill and applicant["experience_years"] >= 2) else "priya does not qualify")

banned_items = {"scissors", "knife", "lighter"}
weight = float(input("Enter baggage weight (kg): "))
item = input("Enter item name: ").lower()

if weight <= 7 and item not in banned_items:
    print("Bag allowed")
else:
    print("Bag not allowed")
    
sample_dict = {
    "emp1": {"name": "Jhon", "salary": 7500},
    "emp2": {"name": "Emma", "salary": 8000},
    "emp3": {"name": "Shyam", "salary": 500},
}
sample_dict["emp3"]["salary"] = 8500

print("Updated dictionary:")
print(sample_dict)

ram_items = {"apple", "banana", "orange"}
laxman_items = {"mango", "kiwi", "grapes"}

if ram_items.isdisjoint(laxman_items):
    print("They picked completely different items")
else:
    print(f"They have some common items: {ram_items & laxman_items}")