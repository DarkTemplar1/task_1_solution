import re
import pandas as pd

_LABEL_ = re.compile(r"^[A-Za-z_]+$")
_ROLE_ = re.compile(r"^\s*([A-Za-z_]+)\s*([+\-*])\s*([A-Za-z_]+)\s*$")


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
   if not isinstance(df, pd.DataFrame) or not isinstance(role, str) or not isinstance(new_column, str):
       return pd.DataFrame([])

   try:
       col_names = list(df.columns)
   except Exception:
       return pd.DataFrame([])

   if any(not isinstance(c, str) or _LABEL_.fullmatch(c) is None for c in col_names):
       return pd.DataFrame([])

   if _LABEL_.fullmatch(new_column) is None:
       return pd.DataFrame([])

   m = _ROLE_.fullmatch(role)
   if not m:
       return pd.DataFrame([])

   left, op, right = m.group(1), m.group(2), m.group(3)

   if left not in df.columns or right not in df.columns:
       return pd.DataFrame([])

   try:
       if op == "+":
           computed = df[left] + df[right]
       elif op == "-":
           computed = df[left] - df[right]
       elif op == "*":
           computed = df[left] * df[right]
       else:
           return pd.DataFrame([])
   except Exception:
       return pd.DataFrame([])

   result = df.copy()
   result[new_column] = computed
   return result

