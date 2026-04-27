
import pandas as pd

data = {
'Product':['Laptop','Phone','Tablet'],
'Sales':[50000,30000,20000]
}

df = pd.DataFrame(data)

print(df)

# Total Sales
print("Total Sales =",df['Sales'].sum())

# Highest Selling Product
print(df.loc[df['Sales'].idxmax()])