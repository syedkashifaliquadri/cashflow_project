import pandas as pd


def calculate_age(dob, valuation_date):
    return int((valuation_date - dob).days / 365)


def process_cashflow(input_path):
    employees = pd.read_csv(input_path)

    # Assumptions
    valuation_date = pd.to_datetime("2024-12-31")
    discount_rate = 0.0545
    salary_increase_rate = 0.05
    retirement_age = 60

    # Mortality lookup
    mortality = {
        35: (0.99771, 0.00229),
        36: (0.99771, 0.00229),
        37: (0.99771, 0.00229),
        38: (0.99771, 0.00229),
        39: (0.99771, 0.00229),
        40: (0.99679, 0.00321),
        45: (0.99537, 0.00463),
        50: (0.99294, 0.00706),
        55: (0.98971, 0.01029),
    }

    results = []

    for _, emp in employees.iterrows():

        emp_id = emp["emp_id"]
        name = emp["emp_name"]
        dob = pd.to_datetime(emp["date_birth"])
        salary = float(str(emp["salary"]).replace(",", ""))

        current_age = calculate_age(dob, valuation_date)

        for age in range(current_age, retirement_age):
            years = age - current_age + 1

            future_salary = salary * ((1 + salary_increase_rate) ** years)

            px, qx = mortality.get(age, (0.99, 0.01))

            expected_outflow = future_salary * qx

            results.append({
                "emp_id": emp_id,
                "emp_name": name,
                "age": age,
                "future_salary": round(future_salary, 2),
                "survival_probability": px,
                "death_probability": qx,
                "expected_death_outflow": round(expected_outflow, 2)
            })

    df = pd.DataFrame(results)

    return df
