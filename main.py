from is_cutting_complete import is_cutting_complete
from get_cut_start_end_dates import get_cut_start_end_dates
import pandas as pd

result_df = pd.DataFrame(columns=["FRS No.", "Is Cutting Complete", "Start Date", "End Date"])

orders_df = pd.read_excel("Orders.xlsx")
no_of_orders = len(orders_df["FRS No."])
idx = 0
for frs in orders_df["FRS No."]:
  result_df.loc[idx, "FRS No."] = frs
  cutting_complete = is_cutting_complete(frs)
  if cutting_complete:
    cutting_status = "Yes"
  else:
    cutting_status = "No"
  result_df.loc[idx, "Is Cuttingting Complete"] = cutting_status
  if cutting_complete:
    start_date, end_date = get_cut_start_end_dates(frs)
    result_df.loc[idx, "Start Date"] = start_date
    result_df.loc[idx, "End Date"] = end_date
  print("Process Completed:", int((idx + 1)/no_of_orders*100), "% --- FRS: ", frs)
  idx += 1

result_df.to_excel("Cutting_start_end_date.xlsx", index=False)

