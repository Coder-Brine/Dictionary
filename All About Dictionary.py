student_data = {
    'id1': {
        'name': ['Daivik'],
        'class': ['VIII'],
        'subject_integration': ['Maths, Science, Coding']
    },
    'id2': {
        'name': ['Divynash'],
        'class': ['VIII'],
        'subject_integration': ['Maths, Science, Coding']
    },
    'id3': {
        'name': ['Shudhish'],
        'class': ['VIII'],
        'subject_integration': ['Maths, Science, Coding']
    },
    'id4': {
        'name': ['Rohan'],
        'class': ['VIII'],
        'subject_integration': ['Maths, Science, Coding']
    },
    'id5': {   
        'name': ['Daivik'],
        'class': ['VIII'],
        'subject_integration': ['Maths, Science, Coding']
    }
}

result = {}
for key, value in student_data.items():
    if value not in result.values(): 
        result[key] = value


print("Unique student records:")
for k, v in result.items():
    print(k, ":", v)


data = {'Codingal': 2, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}

value_to_check = int(input("Enter the value to check frequency: "))
frequency = list(data.values()).count(value_to_check)

print(
    f"The value {value_to_check} occurs {frequency} time(s) in the dictionary.")


country_codes = {
    'india': '0091',
    'australia': '0025',
    'nepal': '00977'
}

country = input("Enter the name of the country: ").lower()

if country in country_codes:
    print(f"The country {country} code is {country_codes[country]}")
else:
    print(f"The country {country} is not in the country_codes")

    
