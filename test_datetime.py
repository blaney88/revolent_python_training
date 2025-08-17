import datetime_exercise as dt
import datetime

expected_date = datetime.date(2025, 8, 21) 
assert dt.add_one_week() == expected_date

assert str(dt.add_one_week()) == "2025-08-21"