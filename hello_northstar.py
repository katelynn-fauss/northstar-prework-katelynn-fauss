weekly_sales = {
    "North":   14200,
    "South":    9100,
    "East":    16700,
    "West":    10800,
    "Central": 12400,
}

values = weekly_sales.values()

total   = sum(values)
count   = len(weekly_sales)
lowest  = min(values)
highest = max(values)
average = total / count

print(f"Sum:     ${total:,}")
print(f"Len:     {count} regions")
print(f"Min:     ${lowest:,}  ({min(weekly_sales, key=weekly_sales.get)})")
print(f"Max:     ${highest:,}  ({max(weekly_sales, key=weekly_sales.get)})")
print(f"Average: ${average:,.2f}\n")

for region, sales in weekly_sales.items():
    is_above_average = sales > average
    print(f"{region:<10} ${sales:>6,}   is_above_average = {is_above_average}")