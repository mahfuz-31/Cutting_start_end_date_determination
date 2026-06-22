import requests as rq
from bs4 import BeautifulSoup

def is_cutting_complete(frs):
  garments_url = "http://192.168.1.150/MIS365/PHPReports/dbl/view.php?page=pro_details&m=Order%20Wise%20Garments%20Status&w=900&OrderNo=" + str(frs)
  response = rq.get(garments_url)
  soup = BeautifulSoup(response.text, 'html.parser')
  for item in soup.find_all('tr'):
    row_data = [cell.get_text(strip=True) for cell in item.find_all('td')]
    if len(row_data) == 13:
      cutting_qty = row_data[3]
      order_qty = row_data[2]
      if cutting_qty != "" and order_qty != "" and int(cutting_qty) >= int(order_qty):
        return True
      else:
        return False
  return False

  