data = 'From stephen.marquard@uct.ac.za Sat Jan 5 09:14:16 2008'
find_gmail_data = data.find("@")
print(find_gmail_data)
find_data_behind_id = data.find(" ", find_gmail_data)
print(find_data_behind_id)
host = data[find_gmail_data+1 : find_data_behind_id]
print(host)