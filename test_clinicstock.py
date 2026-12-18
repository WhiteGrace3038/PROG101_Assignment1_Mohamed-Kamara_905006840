"""Runs the 10 expected-output scenarios from Section 6 of the report."""
import clinicstock as c

c.load_initial_stock()
print("1:"); c.dispense_medicine("Paracetamol", 20); c.check_stock_status("Paracetamol")
print("2:"); c.dispense_medicine("Amoxicillin", 30)
print("3:"); c.dispense_medicine("ORS Sachets", 5)
print("4:"); c.dispense_medicine("Zinc Tablets", 5)
print("5:"); c.dispense_medicine("Paracetamol", -4)
print("6:"); c.check_stock_status("Artemether-Lumefantrine")
print("7:"); c.receive_stock("ORS Sachets", 100, 365); c.check_stock_status("ORS Sachets")
print("8:"); c.check_stock_status("Biscuits")
print("9: (menu choice 9 -> 'Invalid choice. Enter 1 to 5.' handled in main())")
c.med_name.clear(); c.med_qty.clear(); c.med_expiry.clear(); c.load_initial_stock()
print("10:"); c.generate_alert_report()
