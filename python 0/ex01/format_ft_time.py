import datetime


today = datetime.datetime.now()

date = datetime.datetime(1970, 1, 1)

today_seconds = today.timestamp()
date_seconds = date.timestamp()

print(f"Seconds since {date.strftime('%B %d, %Y')},{today_seconds:,.4f} or {today_seconds:.2e} in scientific notation")
print(today.strftime("%b %d %Y"))
