import requests as rq
from bs4 import BeautifulSoup

def get_cut_start_end_dates(frs):
  cutting_url = "http://192.168.1.150/MIS365/PHPReports/dbl/view.php?page=CuttingNew&m=Unit%20wise%20Cutting%20Information%20&w=900&OrderNo=" + str(frs)
  start_date = ""
  end_date = ""
  response = rq.get(cutting_url)
  soup = BeautifulSoup(response.text, 'html.parser')
  rows = []
  for item in soup.find_all('tr'):
    row_data = [cell.get_text(strip=True) for cell in item.find_all('td')]
    if len(row_data) == 7:
      rows.append(row_data)

  start_date = rows[0][0]
  end_date = rows[-1][0]

  return start_date, end_date