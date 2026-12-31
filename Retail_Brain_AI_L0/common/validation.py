"""Row-level source validation; no source values are modified."""
import pandas as pd
from common.business_rules import PRODUCT_PRICES, STORE_NAMES, SALES_CHANNELS

def validate_row(row):
    issues=[]
    required=["Transaction_ID","Date","Store_ID","Store_Name","Product","Sales_Channel","Quantity","Unit_Price_INR","Gross_Sales_INR","Discount_INR","Net_Sales_INR"]
    for col in required:
        if pd.isna(row.get(col)): issues.append(("MISSING_REQUIRED_VALUE",f"Required field {col} is missing.","High"))
    if pd.isna(row.get("Date")): issues.append(("INVALID_DATE","Transaction date is missing or invalid.","High"))
    if not pd.isna(row.get("Store_ID")) and row.get("Store_ID") not in STORE_NAMES: issues.append(("UNKNOWN_STORE","Store_ID is not in the documented store register.","High"))
    elif not pd.isna(row.get("Store_ID")) and row.get("Store_Name") != STORE_NAMES[row.get("Store_ID")]: issues.append(("STORE_NAME_MISMATCH","Store name does not match Store_ID.","Medium"))
    if not pd.isna(row.get("Product")):
        expected=PRODUCT_PRICES.get(row.get("Product"))
        if expected is None: issues.append(("UNKNOWN_PRODUCT","Product is not in the documented product list.","High"))
        elif row.get("Unit_Price_INR") != expected: issues.append(("PRICE_MISMATCH",f"Unit price does not match documented price {expected} INR.","High"))
    if not pd.isna(row.get("Sales_Channel")) and row.get("Sales_Channel") not in SALES_CHANNELS: issues.append(("UNKNOWN_CHANNEL","Sales channel is not documented.","Medium"))
    q=row.get("Quantity"); price=row.get("Unit_Price_INR"); gross=row.get("Gross_Sales_INR"); disc=row.get("Discount_INR"); net=row.get("Net_Sales_INR")
    if pd.notna(q) and (q <= 0 or float(q) != int(q)): issues.append(("INVALID_QUANTITY","Quantity must be a positive whole number.","High"))
    if all(pd.notna(x) for x in [q,price,gross]) and gross != q*price: issues.append(("GROSS_ARITHMETIC_MISMATCH","Gross sales does not equal quantity multiplied by unit price.","High"))
    if all(pd.notna(x) for x in [gross,disc]) and (disc < 0 or disc > gross): issues.append(("INVALID_DISCOUNT","Discount must be between zero and gross sales inclusive.","High"))
    if all(pd.notna(x) for x in [gross,disc,net]) and net != gross-disc: issues.append(("NET_ARITHMETIC_MISMATCH","Net sales does not equal gross sales less discount.","High"))
    if row.get("Record_Status") != "Recorded": issues.append(("SOURCE_REVIEW_FLAG","Source record is marked Needs Review.","Medium"))
    return issues
