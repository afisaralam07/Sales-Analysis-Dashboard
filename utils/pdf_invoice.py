from fpdf import FPDF
from datetime import datetime

class InvoicePDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 16)
        self.set_text_color(40, 40, 40)
        self.cell(0, 0, "INVOICE", ln=True)
        self.set_font("Arial", "", 10)
        self.cell(0, 10, f"Date: {datetime.now().strftime('%d-%m-%Y %H:%M')}", ln=True)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 9)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, "Thank you for shopping with us!", 0, 0, "C")

def generate_invoice(order):
    pdf = InvoicePDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", size=11)
    pdf.set_text_color(0, 0, 0)

    # Customer Details
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 10, "Customer Details", ln=True)
    pdf.set_font("Arial", "", 11)
    pdf.cell(0, 8, f"Name: {order['customer_name']}", ln=True)
    pdf.cell(0, 8, f"Region: {order['region']}, City: {order['city']}", ln=True)
    pdf.ln(5)

    # Order Details Table
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 10, "Order Summary", ln=True)
    pdf.set_font("Arial", "B", 11)
    pdf.cell(60, 8, "Product", 1)
    pdf.cell(30, 8, "Category", 1)
    pdf.cell(20, 8, "Qty", 1)
    pdf.cell(30, 8, "Unit Price", 1)
    pdf.cell(20, 8, "Disc%", 1)
    pdf.cell(30, 8, "Total", 1, ln=True)

    pdf.set_font("Arial", "", 11)
    total = order['quantity'] * order['unit_price'] * (1 - order['discount'] / 100)
    pdf.cell(60, 8, order['product_name'], 1)
    pdf.cell(30, 8, order['category'], 1)
    pdf.cell(20, 8, str(order['quantity']), 1)
    pdf.cell(30, 8, f"INR {order['unit_price']:.2f}", 1)
    pdf.cell(20, 8, f"{order['discount']}%", 1)
    pdf.cell(30, 8, f"INR {total:.2f}", 1, ln=True)

    # Summary
    pdf.ln(10)
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 10, f"Grand Total: INR {total:.2f}", ln=True)

    return pdf.output(dest="S").encode("latin-1", "ignore")
