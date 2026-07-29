import csv

remote_id = "26872"
button_a = "8d1f1d"
button_b = "4d1f1d"
button_d = "1d1f1d"
device_id_column_idx = 5
button_id_idx = 137

with open('signal_capture.csv', mode='r') as file:
   reader = csv.reader(file)
   for row in reader:
      if row[device_id_column_idx] == remote_id:
         if row[button_id_idx] == button_a:
            print("Someone pressed button A on my remote")
         elif row[button_id_idx] == button_b:
            print("Someone pressed button B on my remote")
         elif row[button_id_idx] == button_d:
            print("Someone pressed button D on my remote")
         else:
            print("Remote is producing new signal")
