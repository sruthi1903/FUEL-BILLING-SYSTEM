class ass: 
    global Vno 
    global qty 
    global usd 
    global ftyp 
    global amt 
    global ringgit 
    global run 
 
    def fun0(self): 
        print("\n\t\t Assessment-1") 
        print("----------------------------------------------------------") 
        print("\t\tName : Sruthi s     Eroll No : 27374   Course : HDFD") 
        print("----------------------------------------------------------") 
        print("\t\tVehicle Number Validation") 
        print("----------------------------------------------------------") 
    def fun1(self): 
        self.Vno = input('Enter vehicle no (Example: TN253241):') 
 
        if(len(self.Vno)==0): 
             print('Null input error.') 
             self.fun1() 
 
        elif(len(self.Vno)==8): 
            pass 
        else: 
            print('Vehicle Number must be 8 digit alpha numeric input') 
            self.fun1() 
 
        if(self.Vno[0:2] in ['TN','KL','KA','AP','MH']): 
            pass   
        else: 
            print('First two digits must be any one character set of AP / KA / KL / MH / TN') 
            self.fun1() 
 
        if(self.Vno[2:4]>="01" and self.Vno[2:4]<="99"): 
            pass 
        else: 
            print('Next two digits must be between 1 to 99') 
            self.fun1() 
 
        if(self.Vno[4:8]>="0001" and self.Vno[4:7]<="9999"): 
            pass 
        else: 
            print('Last four digits must be between 1 to 9999') 
            self.fun1() 
 
 
    def fun2(self): 
        self.ftyp = input('Enter the fuel type (Petrol / Diesel)(p/d):')     
        if(len(self.ftyp)==0): 
            print('Null input error') 
            self.fun2() 
        elif(self.ftyp not in['p','P','d','D']): 
            print("Input must be 'p','P','d','D'") 
            self.fun2() 
 
        elif(self.ftyp in['p','P']): 
            print('petrol.') 
 
 
        elif(self.ftyp in['d','D']): 
            print('diesel.') 
 
 
 
 
 
    def fun3(self): 
        self.amt = input('Enter the amount:') 
 
        if(len(self.amt)==0): 
            print('Null input error.') 
            fun3() 
        elif('.' in self.amt): 
            print('Decimal values not accepted.') 
            self.fun3() 
 
        elif(int(self.amt) >=50 and int(self.amt) <=10000): 
            pass 
        elif(int(self.amt) <50 and int(self.amt) >10000): 
 
            print('Amount must be in Range between Rs.50 to Rs.10000.') 
 
 
 
 
 
        self.usd = int(self.amt)/75 
        self.ringgit = int(self.amt)/17.93 
 
        '''print(self.usd) 
        print('{:.2f}'.format(self.usd)) 
        print('{:.2f}'.format(self.ringgit))''' 
 
 
    def fun4(self): 
        print('\n\t\t\tINDIAN OIL CORPORATION \n\t\t\t35, Lakshmi Amman Koil Street,\n\t\t\tPerambur, Chennai 600011.') 
        print('\n--------------------------------------------------------------------------------') 
        print("Vehicle No :",  self.Vno) 
        if(self.ftyp in['p','P']): 
            self.qty = int(self.amt)/101.40 
        elif(self.ftyp in['d','D']): 
            self.qty = int(self.amt)/91.43 
 
        print("Type of Fuel :", self.ftyp) 
        print("Filled Amount :", self.amt) 
        print("Filled Qty {:.2f} and usd {:.2f} and ringgit  {:.2f} ".format(self.qty,self.usd,self.ringgit)) 
        print('\n--------------------------------------------------------------------------------') 
        print("\n\t\tThank You !!! Welcome !!!") 
 
 
    def fun5(self): 
        self.run=input('Do you want to run again (Yes / No):') 
        if(self.run==0): 
            print('Null input error.') 
            self.fun5() 
 
        elif(self.run not in ['y','Y','n','N']): 
            print("Input must be 'y','Y','n','N'") 
            self.fun5() 
 
        elif(self.run in ['y','Y']): 
            self.fun0() 
            self.fun1() 
            self.fun2() 
            self.fun3() 
            self.fun4() 
            self.fun5() 
        elif(self.run in ['n','N']): 
             print('Promgram ended.') 
s=ass() 
s.fun0() 
s.fun1() 
s.fun2() 
s.fun3() 
s.fun4() 
s.fun5()
