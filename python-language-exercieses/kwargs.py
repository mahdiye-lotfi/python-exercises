
def calculate_salary(salary, **kwargs):
    if kwargs.get("is_married") == True:
        salary += 500000

    children = kwargs.get("children", 0)
    salary += children * 200000

    return salary


print(calculate_salary(10000000, is_married=True, children=2))
