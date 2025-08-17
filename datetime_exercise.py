import datetime

def add_one_week():
   today = datetime.date.today()
   add_week = datetime.timedelta(days=7)
   return today + add_week 