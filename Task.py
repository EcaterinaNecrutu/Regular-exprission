import csv
from pprint import pprint
import re

with open('phonebook_raw.csv' , encoding='utf-8') as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)

for elem in contacts_list :
  elem_zero = elem[0]
  elem_first = elem[1]
  elem_zero_list = elem_zero.split()
  elem_first_list = elem_first.split()

  if len(elem_zero_list) == 3 :
    elem[0]=elem_zero_list[0]
    elem[1] = elem_zero_list[1]
    elem[2] = elem_zero_list[2]

  if len(elem_zero_list) == 2 :
    elem[0]=elem_zero_list[0]
    elem[1] = elem_zero_list[1]

  if len(elem_first_list) == 2 :
    elem[1] = elem_first_list[0]
    elem[2] = elem_first_list[1]

for i in range(len(contacts_list)):
    for q in range(i + 1, len(contacts_list)):
        for j in range(len(contacts_list[0])):
            if contacts_list[i][0] == contacts_list[q][0]  and contacts_list[i][1] == contacts_list[q][1] and contacts_list[i][j] == '':
                contacts_list[i][j]+=contacts_list[q][j]


double_list=[]

out_list = []
for el in contacts_list:
    doub = " ".join(el[:2])
    if doub not in double_list :
        double_list.append(doub)
        out_list.append(el)

pattern =r"(\+7|8)\s*\(?(495)\)?[\s-]*(\d{3})[-]*(\d{2})[\s-]*(\d+)\s*\(?(доб.)?\s?(\d+)?\)?"
sub_ = r" +7(\2)\3-\4-\5 \6\7 "

contacts_list_out = []
for elem in out_list:
    elem_list=[]
    for el in elem:
        result = re.sub(pattern, sub_, el)
        elem_list.append(result)
    contacts_list_out.append(elem_list)

with open('phonebook.csv', 'w',encoding='utf-8') as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(contacts_list_out)