import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
print("VARIOUS ENGINEERING COURSES IN INDIA")
#converting excel into dataframe
df1=pd.read_csv("/Users/harneetkaurbhatia/Downloads/engineering branch analysis.csv")
print(df1)
#printing main contents
print("MAIN MENU")
print("Data visualisation")
print("1. Line graph")
print("2. Bar graph")
print("3. Histogram")
print(" ")
print("Modifying dataframe")
print("4. Access rows and columns")
print("5. Modifying data")
print("6. Adding rows and columns")
print("7. Renaming rows and columns")
print("8. Deleting rows or columns")
print(" ")
ch=int(input("Enter a choice from the main menu: "))
#Plotting line graph
if ch==1:
    print(" ")
    print("a. Courses vs No. of colleges offering the course")
    print("b. Courses vs Private colleges offering the course")
    print("c. Courses vs Public colleges offering the course")
    print("d. Courses vs Average Salary in that course")
    print("e. Courses vs Highest salary in that course")
    print(" ")
    ch1=input("Enter the choice of graph to be plotted: ")
    if ch1=="a":
        plt.plot(df1.Course_Name,df1.Total_colleges)
        plt.xlabel("Name of the course")
        plt.ylabel("No. of colleges offering the course")
        plt.show()
    elif ch1=="b":
        plt.plot(df1.Course_Name,df1.Private_colleges)
        plt.xlabel("Name of the course")
        plt.ylabel("No. of private colleges offering the course")
        plt.show()
    elif ch1=="c":
        plt.plot(df1.Course_Name,df1.Public_colleges)
        plt.xlabel("Name of the course")
        plt.ylabel("No. of public colleges offering the course")
        plt.show()
    elif ch1=="d":
        plt.plot(df1.Course_Name,df1.Avg_Salary)
        plt.xlabel("Name of the course")
        plt.ylabel("Average salary")
        plt.show()
    else:
        plt.plot(df1.Course_Name,df1.Highest_Salary)
        plt.xlabel("Name of the course")
        plt.ylabel("Highest salary")
        plt.show()
#Plotting Bar graph
elif ch==2:
    print(" ")
    print("a. Courses vs No. of colleges offering the course")
    print("b. Courses vs Private colleges offering the course")
    print("c. Courses vs Public colleges offering the course")
    print("d. Courses vs Average Salary in that course")
    print("e. Courses vs Highest salary in that course")
    print(" ")
    ch2=input("Enter the choice of graph to be plotted: ")
    if ch2=="a":
        plt.bar(df1.Course_Name,df1.Total_colleges,color="purple",width=0.3)
        plt.xlabel("Name of the course")
        plt.ylabel("No. of colleges offering the course")
        plt.show()
    elif ch2=="b":
        plt.bar(df1.Course_Name,df1.Private_colleges,color="purple",width=0.3)
        plt.xlabel("Name of the course")
        plt.ylabel("No. of private colleges offering the course")
        plt.show()
    elif ch2=="c":
        plt.bar(df1.Course_Name,df1.Public_colleges,color="purple",width=0.3)
        plt.xlabel("Name of the course")
        plt.ylabel("No. of public colleges offering the course")
        plt.show()
    elif ch2=="d":
        plt.bar(df1.Course_Name,df1.Avg_Salary,color="purple",width=0.3)
        plt.xlabel("Name of the course")
        plt.ylabel("Average salary")
        plt.show()
    else:
        plt.bar(df1.Course_Name,df1.Highest_Salary,color="purple",width=0.3)
        plt.xlabel("Name of the course")
        plt.ylabel("Highest salary")
        plt.show()
#Plotting histogram
elif ch==3:
    print(" ")
    print("a. No. of colleges offering the course")
    print("b. Private colleges offering the course")
    print("c. Public colleges offering the course")
    print("d. Average Salary in that course")
    print("e. Highest salary in that course")
    print(" ")
    ch3=input("Enter the choice of graph to be plotted: ")
    if ch3=="a":
        plt.hist(df1.Total_colleges,color="pink",histtype="stepfilled")
        plt.show()
    elif ch3=="b":
        plt.hist(df1.Private_colleges,color="pink",histtype="stepfilled")
        plt.show()
    elif ch3=="c":
        plt.hist(df1.Public_colleges,color="pink",histtype="stepfilled")
        plt.show()
    elif ch3=="d":
        plt.hist(df1.Avg_Salary,color="pink",histtype="stepfilled")
        plt.show()
    else:
        plt.hist(df1.Highest_Salary,color="pink",histtype="stepfilled")
        plt.show()
#Accessing rows and columns
elif ch==4:
    print(" ")
    print("Please enter the required choices for accessing specific rows and columns")
    strow=int(input("Enter label of starting row: "))
    erow=int(input("Enter label of ending row: "))
    stcol=input("Enter name of starting column: ")
    ecol=input("Enter name of ending column: ")
    a1=df1.loc[strow:erow,stcol:ecol]
    print(" ")
    print("THE REQUIRED ROWS AND COLUMNS ARE-")
    print(" ")
    print(a1)
#Modifying data from a row and column
elif ch==5:
    print(" ")
    print("Please enter below choices for modifying data")
    strow=int(input("Enter label of row: "))
    stcol=input("Enter name of column: ")
    data=float(input("Enter the new value: "))
    df1.loc[strow,stcol]=data
    print(df1)
#Adding rows or columns
elif ch==6:
    print(" ")
    print("a. Add a row")
    print("b. Add a column")
    print(" ")
    ch6=input("Enter any one choice from the above menu: ")
    print(" ")
    #Adding of row
    if ch6=="a":
        nrow=int(input("Enter label(integer) for the new row to be added: "))
        stcol=input("Enter name of starting column: ")
        ecol=input("Enter name of ending column: ")
        df2=df1.loc[:,stcol:ecol]
        n=len(df2.columns)
        l1=[]
        print("Start entering the values to be added in the row")
        for i in range(0,n):
            val=float(input("Value: "))
            l1.append(val)
        df1.loc[nrow,stcol:ecol]=l1
        nm=input("Enter the course name: ")
        df1.loc[13,"Course_Name"]=nm
        print(" ")
        print("THE NEW ROW HAS BEEN ADDED")
        print(" ")
        print(df1)
    #Adding of column
    else:
        ncol=input("Enter name of the new column: ")
        strow=int(input("Enter name of starting row: "))
        erow=int(input("Enter name of ending row: "))
        df2=df1.loc[strow:erow,:]
        n=len(df2)
        l1=[]
        print("Start entering the values to be added in the column")
        for i in range(0,n):
            val=float(input("Value: "))
            l1.append(val)
        df1.loc[strow:erow,ncol]=l1
        print(" ")
        print("THE NEW COLUMN HAS BEEN ADDED")
        print(" ")
        print(df1)
#Renaming rows or columns
elif ch==7:
    print(" ")
    print("a. Rename a row")
    print("b. Rename a column")
    print(" ")
    ch7=input("Enter a choice from the above menu: ")
    if ch7=="a":
        row=int(input("Enter label of the row to be renamed: "))
        nlabel=input("Enter new label for the row: ")
        df1.rename(index={row:nlabel})
        print(" ")
        print(df1)
        

        
        
        
        
    
    
    
    
     
        
        
        
        
    
    
        
        
        



