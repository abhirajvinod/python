def sales_report():
    print("Sales Report Generated")
def inventory_report():
    print("Inventory Report Generated")
def generate_report(report_func):
    report_func()
generate_report(sales_report)
generate_report(inventory_report)