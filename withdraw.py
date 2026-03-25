def calculate_net_amount_sbp(amount_rub):
    """Calculate net amount for SBP withdrawal"""
    commission_percent = 6
    min_commission = 60

    commission = amount_rub * commission_percent / 100
    commission = max(commission, min_commission)

    net_amount = amount_rub - commission
    return net_amount

def calculate_net_amount_cards_rf(amount_rub):
    """Calculate net amount for Russian cards withdrawal"""
    commission_percent = 6
    min_commission = 60

    commission = amount_rub * commission_percent / 100
    commission = max(commission, min_commission)

    net_amount = amount_rub - commission
    return net_amount

def calculate_net_amount_usdt_trc20(amount_rub, rub_usdt_rate, usdt_rub_rate):
    """Calculate net amount for USDT TRC20 withdrawal"""
    commission_percent = 4
    fixed_fee_usdt = 1

    amount_usdt = amount_rub / rub_usdt_rate
    commission_usdt = amount_usdt * commission_percent / 100
    total_commission_usdt = commission_usdt + fixed_fee_usdt
    net_amount_usdt = amount_usdt - total_commission_usdt
    net_amount_rub = net_amount_usdt * usdt_rub_rate
    return net_amount_rub

def calculate_net_amount_foreign_cards(amount_rub):
    """Calculate net amount for foreign cards withdrawal"""
    commission_percent = 10
    min_commission = 150

    commission = amount_rub * commission_percent / 100
    commission = max(commission, min_commission)

    net_amount = amount_rub - commission
    return net_amount

def calculate_net_amount_yoomoney(amount_rub):
    """Calculate net amount for YooMoney withdrawal"""
    commission_percent = 6
    min_commission = 60

    commission = amount_rub * commission_percent / 100
    commission = max(commission, min_commission)

    net_amount = amount_rub - commission
    return net_amount

def is_valid_amount_sbp(amount_rub):
    """Check if amount is valid for SBP withdrawal"""
    min_amount = 500
    max_amount = 79000
    return min_amount <= amount_rub <= max_amount

def is_valid_amount_cards_rf(amount_rub):
    """Check if amount is valid for Russian cards withdrawal"""
    min_amount = 500
    max_amount = 79788
    return min_amount <= amount_rub <= max_amount

def is_valid_amount_usdt_trc20(amount_rub):
    """Check if amount is valid for USDT TRC20 withdrawal"""
    min_amount = 1000
    max_amount = 700000
    return min_amount <= amount_rub <= max_amount

def is_valid_amount_foreign_cards(amount_rub):
    """Check if amount is valid for foreign cards withdrawal"""
    min_amount = 1150
    max_amount = 100000
    return min_amount <= amount_rub <= max_amount

def is_valid_amount_yoomoney(amount_rub):
    """Check if amount is valid for YooMoney withdrawal"""
    min_amount = 500
    max_amount = 79000
    return min_amount <= amount_rub <= max_amount

def select_optimal_withdrawal_method(amount_rub, rub_usdt_rate, usdt_rub_rate):
    """
    Select the optimal withdrawal method based on maximum net amount received

    Parameters:
    amount_rub (float): Amount to withdraw in RUB
    rub_usdt_rate (float): Exchange rate from RUB to USDT (Playerok)
    usdt_rub_rate (float): Exchange rate from USDT to RUB (Altyn)

    Returns:
    tuple: (method_name, net_amount)
    """
    methods = {}

    if is_valid_amount_sbp(amount_rub):
        methods["SBP"] = calculate_net_amount_sbp(amount_rub)

    if is_valid_amount_cards_rf(amount_rub):
        methods["Карты РФ"] = calculate_net_amount_cards_rf(amount_rub)

    if is_valid_amount_usdt_trc20(amount_rub):
        methods["USDT TRC20"] = calculate_net_amount_usdt_trc20(amount_rub, rub_usdt_rate, usdt_rub_rate)

    if is_valid_amount_foreign_cards(amount_rub):
        methods["Иностранные карты"] = calculate_net_amount_foreign_cards(amount_rub)

    if is_valid_amount_yoomoney(amount_rub):
        methods["ЮMoney"] = calculate_net_amount_yoomoney(amount_rub)

    if not methods:
        return None, 0

    optimal_method = max(methods, key=methods.get)
    max_net_amount = methods[optimal_method]

    return optimal_method, max_net_amount

def main():
    """
    Main program that implements the requested functionality:
    1. Input withdrawal amount in RUB
    2. Input RUB -> USDT exchange rate (Playerok)
    3. Input USDT -> RUB exchange rate (Altyn)
    4. Output: optimal withdrawal method for this amount
    """
    print("Программа для расчета оптимального способа вывода")
    print("=" * 50)

    try:
        amount_rub = float(input("Введите сумму вывода в рублях: "))
        rub_usdt_rate = float(input("Введите курс обмена RUB -> USDT (Playerok): "))
        usdt_rub_rate = float(input("Введите курс обмена USDT -> RUB (Altyn): "))

        optimal_method, net_amount = select_optimal_withdrawal_method(amount_rub, rub_usdt_rate, usdt_rub_rate)

        if optimal_method is None:
            print("\nОшибка: Нет доступных способов вывода для указанной суммы")
            return

        print(f"\nРезультаты расчета для суммы {amount_rub:,.2f} RUB:")
        print(f"Оптимальный способ вывода: {optimal_method}")
        print(f"Чистая сумма после вывода: {net_amount:,.2f} RUB")

        print("\nДетали по всем доступным способам:")
        methods_details = {}
        if is_valid_amount_sbp(amount_rub):
            methods_details["SBP"] = calculate_net_amount_sbp(amount_rub)
        if is_valid_amount_cards_rf(amount_rub):
            methods_details["Карты РФ"] = calculate_net_amount_cards_rf(amount_rub)
        if is_valid_amount_usdt_trc20(amount_rub):
            methods_details["USDT TRC20"] = calculate_net_amount_usdt_trc20(amount_rub, rub_usdt_rate, usdt_rub_rate)
        if is_valid_amount_foreign_cards(amount_rub):
            methods_details["Иностранные карты"] = calculate_net_amount_foreign_cards(amount_rub)
        if is_valid_amount_yoomoney(amount_rub):
            methods_details["ЮMoney"] = calculate_net_amount_yoomoney(amount_rub)

        for method, net in methods_details.items():
            marker = " *" if method == optimal_method else ""
            print(f"  {method}: {net:,.2f} RUB{marker}")

    except ValueError:
        print("Ошибка: Пожалуйста, введите корректные числовые значения")
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()
