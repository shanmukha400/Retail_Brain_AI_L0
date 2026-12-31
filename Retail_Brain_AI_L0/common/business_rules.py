"""Single source of truth for the educational case-study rules."""
from config import PRODUCT_PRICES, STORE_NAMES, SALES_CHANNELS, REPORTING_CUTOFF
CURRENCY = "INR"
SYNTHETIC_LABEL = "SYNTHETIC / INVENTED EDUCATIONAL DATA"
BUSINESS_RULE_TEXT = {
    "gross": "Gross Sales = Quantity × Unit Price",
    "net": "Net Sales = Gross Sales − Discount",
    "discount": "Discount must be between zero and gross sales inclusive",
    "missing_report": "Missing daily reports remain UNKNOWN, never zero",
    "confirmed_zero": "Confirmed Zero Sales is an explicit reported zero",
}

def gross_sales(quantity, unit_price): return quantity * unit_price
def net_sales(gross, discount): return gross - discount
def valid_discount(gross, discount): return discount >= 0 and discount <= gross
def expected_unit_price(product): return PRODUCT_PRICES.get(product)
