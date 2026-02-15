import pandas as pd
from solution import add_virtual_column

mp1 = pd.read_csv("data.csv")

print("Original:")
print(mp1)

print("\nAdd sum:")
print(add_virtual_column(mp1, "a +  b", "sum"))

print("\nAdd multiplication:")
print(add_virtual_column(mp1, "a*              b", "prod"))

print("\nAdd difference:")
print(add_virtual_column(mp1, "a - b", "diff"))

df1 = pd.read_csv("magazyn.csv")
print("Original:")
print(df1)

# Compute total = quantity * price
out = add_virtual_column(df1, "quantity * price", "total")

print("\nAfter add_virtual_column:")
print(out)

# Quick correctness checks
if out.empty:
    raise AssertionError("Returned empty DataFrame -> invalid role/labels or missing columns.")

expected = df1["quantity"] * df1["price"]
assert "total" in out.columns, "Missing 'total' column in result."
assert out["total"].equals(expected), f"Totals incorrect.\nGot:\n{out['total']}\nExpected:\n{expected}"

print("\n✅ OK: total == quantity * price for all rows")