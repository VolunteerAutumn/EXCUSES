# My sincerest apologies, but the task
# was NOT INFORMATIVE AT ALL.
# So I did whatever I thought I was doing correctly.
def format_for(organization):
    def decorator(func):
        def wrapper(*args, **kwargs):
            report = func(*args, **kwargs)
            
            if organization == "Tax Office":
                return f"--- OFFICIAL TAX REPORT ---\n{report}\n--- END OF REPORT ---"
            elif organization == "Bank":
                return f"[BANK COPY]\n{report}\n--- END OF REPORT ---"
            elif organization == "Internal":
                return f"*** INTERNAL USE ONLY ***\n{report}\n--- END OF REPORT ---"
            
            return report  # Default fallback
        return wrapper
    return decorator


def generate_base_report(data):
    return (f"Total Income: ${data['income']}\n"
            f"Total Expenses: ${data['expenses']}\n"
            f"Net Profit: ${data['income'] - data['expenses']}")


@format_for("Tax Office")
def generate_tax_report(data):
    return generate_base_report(data)

@format_for("Bank")
def generate_bank_report(data):
    return generate_base_report(data)


if __name__ == "__main__":
    financial_data = {
        'income': 100000,
        'expenses': 50000
    }
    
    print("--- Sending to Tax Office ---")
    print(generate_tax_report(financial_data))
    
    print("\n--- Sending to Bank ---")
    print(generate_bank_report(financial_data))
