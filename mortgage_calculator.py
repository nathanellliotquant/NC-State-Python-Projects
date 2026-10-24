"""
   Author:  [Nathan Sylvester]
    Class:  CSC 111 Fall 2026

  Program:  Mortgage calculator
  Purpose:  [The purpose of this program is to compute calculations related to house mortgages.]

  Bugs: [None]

"""

#=============================================================================
# IMPORT STATEMENTS
#=============================================================================
import math

#=============================================================================
# PROVIDED FUNCTIONS
#=============================================================================
def make_table_header():
    """
    Provides formatting for table with title and headings
        Parameters: none
        Returns: none
    """
    print(f"{'Amortization Table':^78}")
    print( )
    print(f"{'Payment':^8} {'Interest Payment':^18} {'Principal Payment':^20} {'Principal Balance':^20} {'PMI':^9}")
    print(f"{'#':^8} {'($)':^18} {'($)':^20} {'($)':^20} {'($)':^9}")
    print("="*78)

def get_price():
    """
    Prompts user for price and validates value
        Parameters: none
        Returns: price(float)
    """
    price = float(input("Enter the purchase price of your home: $"))
    #Check for validity and reprompt user if necessary
    while price < 0 or price > 1_000_000_000_000:
        price = float(input("Invalid price. Please re-enter the purchase price of your home: $"))
    return price

def print_menu():
    """
    Prints the menu for the main function
        Parameters: none
        Returns: none
    """
    print()
    print("Choose from the following options:")
    print('1) Recalculate the monthly payment for a new loan')
    print('2) Display amortization table for loan')
    print('3) Exit the program')
    print('4) Try the interest comparator')

#=============================================================================
# SPECIFIED FUNCTIONS
#=============================================================================
def calc_LTV(price, down_pmt):
   """
   Determines loan-to-value ratio
     Parameters: price(float): purchase price
       down_pmt(float): down payment
     Returns: (float): loan-to-value ratio (%)
    """
    #This line calculates the LTV ratio
   loan_amount = price - down_pmt
   LTV = (loan_amount/price)*100

   #This line returns the variable whose value = the LTV ratio
   return LTV

def find_loan_rate(term,ltv):
   """
   Determines interest rate for loan
     Parameters: term(int): term (years)
          ltv(float): loan-to-value ratio (%)
     Returns: (float): annual interest rate(%)
    """
   if term <= 10:
       if ltv <= 80:
           return 4.375
       elif ltv <= 90:
           return 4.50
       elif ltv < 100:
           return 4.625
   elif term <=15:
       if ltv <= 90:
           return 4.75
       elif ltv <= 100:
           return 5.25
   elif term <=20:
       if ltv <= 90:
           return 4.875
       elif ltv <= 100:
           return 5.625
   elif term <=30:
       if ltv <= 90:
           return 5.750
       elif ltv <= 100:
           return 6.375

def calc_monthly_PMT(price,ltv,term):
   """
   Calculates, outputs, returns monthly mortgage payment
       Parameters: price(float): purchase price ($)
           ltv(float): loan-to-value ratio (%)
           term(int): term (years)
       Returns: (float): monthly payment ($)

    For the calculations, I will split the formula into a few parts:
    pmt = P * (a / b)
    
    where
        P = principle loan amnt
        a = (r/n)(1+(r/n))**(nt)
        b = ((1 + r/n)**(nt)) - 1
   """
   #This sections assigns the parameters and constant values to variables
   n = 12
   P = price * (ltv/100)
   r = find_loan_rate(term, ltv) / 100

   #This section calculates everything

   a = (r/n)*((1+(r/n))**(n*term))
   b = ((1 + r/n)**(n*term)) - 1
   pmt = (P * (a / b))
   pmt = round(pmt, 2)

   print(f"Monthly Payment = ${pmt:,.2f}")
   return pmt

def calc_PMI(price,ltv):
   """
   Calculates monthly PMI (private mortgage insurance) payment
     Parameters: price(float): purchase price ($)
       ltv(float): loan-to-value ratio (%)
     Returns: (float): pmi payment 
   """
   if ltv > 95:
       anual_pmi_rate = 0.01040
   elif ltv > 90:
       anual_pmi_rate = 0.00875
   elif ltv > 85:
       anual_pmi_rate = 0.00685
   elif ltv > 80:
       anual_pmi_rate = 0.00475
   else:
       anual_pmi_rate = 0.0

   loan_amount = price * (ltv / 100)
   monthly_pmi = (loan_amount * anual_pmi_rate) / 12.0
   monthly_pmi = round(monthly_pmi, 2)
   return monthly_pmi

def print_loan_details(price, ltv, term):
   """
   Outputs a formatted string with loan details
     Parameters: price(float): purchase price ($)
       ltv(float): loan-to-value ratio (%)
       term(int): term (years)
     Returns: none
   """
   loan_amount = price * (ltv/100)
   if ltv <= 90:
           ltv_range = "90% or less"
   elif ltv <= 100:
           ltv_range = "90.1-100%"

   print(f"Purchase Price: ${price:,.2f}")
   print(f"Loan amount: ${loan_amount:,.2f}")
   print(f"Loan description: {term}-Year Fixed, {ltv_range} LTV at {find_loan_rate(term,ltv):.3f}%")

def print_table(price,ltv,term,pmt):
   """
   Outputs an amortization table that shows monthly interest payments, principal payments,
       and outstanding balance; outputs accumulated totals for interest and grand total of
       payments apply PMI, prints values in the tabl
     Parameters: price(float): purchase price ($)
       ltv(float): loan-to-value ratio (%)
       term(int): term of the loan (years)
       pmt(float): monthly payment ($)
     Returns: none
   """

   m=0
   interest_payment = 0
   principal_payment = 0
   principal_balance = price * (ltv / 100)
   make_table_header()

   total_interest = 0
   total_pmt_to_principle = principal_balance 
   total_pmi_paid = 0
   total_payments = 0


   while m <= term * 12:
       current_ltv = principal_balance / price * 100
       PMI = calc_PMI(price,ltv)

       if m == 0:
           print(f"{m:>4}{principal_balance:>58,.2f}")
           m+= 1

       else:
           interest_payment = round((((find_loan_rate(term,ltv)/100)/12) * principal_balance),2)
           principal_payment = round((pmt - interest_payment),2)
           principal_balance = round((principal_balance - principal_payment),2)

           total_interest += interest_payment

           if current_ltv >= 80:
               PMI = calc_PMI(price,ltv)

               total_pmi_paid += PMI

               total_payments += PMI
           else:
               PMI = 0
               

           print(f"{m:>4}{interest_payment:>17,.2f}{principal_payment:>20,.2f}{principal_balance:>21,.2f}{PMI:>15,.2f}")

           

           m+= 1

   total_payments += total_interest + total_pmt_to_principle

   print("==============================================================================")
   print("\n")
   print(f"Total interest paid: ${total_interest:>55,.2f}")
   print(f"Total payment to principal: ${total_pmt_to_principle:>44,.2f}")
   print(f"Total PMI paid: ${total_pmi_paid:>60,.2f}")
   print(f"Total payments: ${total_payments:>60,.2f}")

   # This return is exclusively for the use of the interst_comparator function
   return total_interest
       

#=============================================================================
# OPEN-ENDED FUNCTIONS
#=============================================================================
def get_term():
    term = 0
    while term == 0:
        term = int(input("Enter the term of the loan in years (10, 15, 20, or 30): "))
        if term == 10:
            return 10
        elif term == 15:
            return 15
        elif term == 20:
            return 20
        elif term == 30:
            return 30
        else:
            term = 0

def get_down_payment(price):
    down_pmt = float(input("Enter your down payment: $"))

    while down_pmt < 0 or down_pmt > price:
        down_pmt = float(input("Enter your down payment: $"))

    return down_pmt

#=============================================================================
# CUSTOM FUNCTION
#=============================================================================
def interest_generator(price,ltv,term,pmt):
    m=0
    interest_payment = 0
    principal_payment = 0
    principal_balance = price * (ltv / 100)
    
    total_interest = 0
    total_pmt_to_principle = principal_balance 
    total_pmi_paid = 0
    total_payments = 0
    
    
    while m <= term * 12:
        current_ltv = principal_balance / price * 100
        PMI = calc_PMI(price,ltv)
    
        if m == 0:
            m+= 1
    
        else:
            interest_payment = round((((find_loan_rate(term,ltv)/100)/12) * principal_balance),2)
            principal_payment = round((pmt - interest_payment),2)
            principal_balance = round((principal_balance - principal_payment),2)
    
            total_interest += interest_payment
    
            if current_ltv >= 80:
                PMI = calc_PMI(price,ltv)
    
                total_pmi_paid += PMI
    
                total_payments += PMI
            else:
                PMI = 0
                m+= 1
    
    total_payments += total_interest + total_pmt_to_principle
    
    # This return is exclusively for the use of the interst_comparator function
    return total_interest

def interest_comparator():

    print("\n")
    print("Welcome to the interest comparator!")
    print("The way this device works is you will input two term lengths")
    print("and the comparator will output the amount of interest you would")
    print("end up paying for each amount of time")
    print("\n")

    term1 = int(input("Please enter term length 1: "))
    term2 = int(input("Please enter term length 2: "))

    price = get_price()
    down_pmt = get_down_payment(price)
    ltv = calc_LTV(price, down_pmt)
    pmt1 = calc_monthly_PMT(price, ltv, term1)
    pmt2 = calc_monthly_PMT(price, ltv, term2)
    
    interest1 = interest_generator(price, ltv, term1, pmt1)
    interest2 = interest_generator(price, ltv, term2, pmt2)

    print()
    print("Given the first term length, you would have")
    print(f"to pay ${interest1:,.2f} in interest.")
    print()
    print("Given the second term length, you would have")
    print(f"to pay ${interest2:,.2f} in interest.")




#=============================================================================
# MAIN FUNCTION
#=============================================================================
def main():
    """
    Describe the main function for this program. 
    """
    # TODO: Write the main steps of your program here.

    print("                     Welcome to the Mortgage Calculator                     ")
    print("==============================================================================")

    price = get_price()
    term = get_term()
    down_pmt = get_down_payment(price)
    ltv = calc_LTV(price, down_pmt)
    pmt = calc_monthly_PMT(price, ltv, term)
    loan_rate = find_loan_rate(term, ltv)
    pmi = calc_PMI(price,ltv)

    print()
    print_loan_details(price, ltv, term)
    calc_monthly_PMT(price,ltv,term)


    print_menu()
    option = input()

    while option != "3":
        if option == "1":

            print()
            print("Recalculating monthly payment...")

            term = get_term()
            down_pmt = get_down_payment(price)
            ltv = calc_LTV(price, down_pmt)
            pmt = calc_monthly_PMT(price, ltv, term)
            loan_rate = find_loan_rate(term, ltv)
            pmi = calc_PMI(price,ltv)
            
            print()
            print_loan_details(price, ltv, term)
            print(f"Monthly Payment: ${pmt:,.2f}")


            print_menu()
            option = input()

        elif option == "2":
            print_table(price,ltv,term,pmt)
            print_menu()
            option = input()

        elif option == "4":
            interest_comparator()

            print_menu()
            option = input()

        else:
            print("Invalid input")

            print_menu()
            option = input()

    print("Thank you for using the mortgage calculator. Good-bye!")

#=============================================================================
# MAIN PROGRAM
#=============================================================================

if __name__ == "__main__":
    main()
