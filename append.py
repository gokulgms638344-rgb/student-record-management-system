import csv

with open("student-details.csv",'a') as Afile:
    csv_writer=csv.writer(Afile,delimiter=',')
    csv_writer.writerow(['103','dinesh','22','c','98'])
    csv_writer.writerow(['104','arun','21','c++','89'])
    csv_writer.writerow(['105','kumar','23','html','85'])