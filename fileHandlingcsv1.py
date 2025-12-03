import csv
#with open("college_student_management_data.csv",mode='r') as file:
    #csv_reader=csv.reader(file)
    
with open("student-details.csv",mode='w') as Wfile:
    
    csv_writer=csv.writer(Wfile)
    csv_writer=csv.writer(Wfile, delimiter=',')
    csv_writer.writerow(['student_id','Name','Age','Course','marks'])
    csv_writer.writerow(['101','Bhuvanesh',21,'Python',88.5])
    csv_writer.writerow(['102','singh',22,'Java',92.0])
    
    #for row in csv_reader:
        #csv_writer.writerrow(row)
    
        
        