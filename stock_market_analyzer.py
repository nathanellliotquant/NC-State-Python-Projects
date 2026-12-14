"""
   Author:  [Nathan Sylvester]
    Email:  [nesylve2@ncsu.edu]
    Class:  CSC 111 Fall 2026
      Lab:  [209]

  Program:  Project 2 - Stock Market Data Analyzer
  Purpose:  [A one-paragraph description of what this program does.]
  Partner's name: Chris Aldighieri (cjaldigh@ncsu.edu)

  Bugs: [None]

"""

#=============================================================================
# IMPORT STATEMENTS
#=============================================================================
import math
import csv
import matplotlib.pyplot as plt
import numpy as np

#=============================================================================
# PROVIDED FUNCTIONS
#=============================================================================
def print_menu():
    # This function prints main program statements to prompt user
    """Display the main program menu."""
    print("STOCK MARKET DATA ANALYZER")
    print("Five-Year Historical Data")
    print("=" * 35)
    print("0. Exit")
    print("1. Analyze a stock")
    print("2. Plot stock prices and volume")
    print("3. Compare stock performance")
    print("4. Investment Calculator")

def print_available_stocks():
    # This function prints available stocks for user to choose from
    """Display the list of available stocks and tickers."""
    print("Available stocks:")
    print("BA   - Boeing")
    print("CEG  - Constellation Energy")
    print("TSLA - Tesla")

def get_company_name(ticker):
    """
    Return full company name corresponding to a ticker.

    Parameters:
        ticker(str): Stock ticker code.

    Returns:
        (str): Full company name.
    """
    # This function maps each ticker to their company name
    companies = {
        "BA": "Boeing",
        "CEG": "Constellation Energy",
        "TSLA": "Tesla"
    }
    return companies[ticker]

def print_stock_analysis(company_name, last, statistics, up_days, price_changes):
    """
    Display the formatted five-year analysis report for a stock.

    Parameters:
        company_name(str): Name of the company.

        latest(tuple): A tuple containing the most recent stock information in the following order:
                       - latest_price (float): Most recent closing price.
                       - latest_date (str): Date of the most recent closing price.

        statistics(dict): Calculated summary statistics dictionary.

        up_days(int): Number of positive trading days.

        price_changes(tuple): A tuple containing information about the largest single-day rise and drop in the following order:
                              - rise_date (str): Date of the largest percentage increase.
                              - largest_rise (float): Largest percentage increase.
                              - drop_date (str): Date of the largest percentage decrease.
                              - largest_drop (float): Largest percentage decrease.
    """
    # Convert tuples into variavles
    last_price, last_date = last
    rise_date, largest_rise, drop_date, largest_drop = price_changes
    # This displays report for stock analysis
    print(f"{company_name.upper()} FIVE-YEAR STOCK ANALYSIS")
    print("=" * 50)
    print(f"Last closing price: ${last_price:.2f} -- {last_date}")
    print(f"Lowest closing price: ${statistics['lowest_close']:.2f} -- {statistics['lowest_date']}")
    print(f"Highest closing price: ${statistics['highest_close']:.2f} -- {statistics['highest_date']}")
    print(f"Average closing price: ${statistics['average_close']:.2f}")
    print(f"Average trading volume: {statistics['average_volume']:,} shares")
    print(f"Number of up days: {up_days}")
    print(f"Largest one-day rise: {largest_rise:.2f}% -- {rise_date}")
    print(f"Largest one-day drop: {largest_drop:.2f}% -- {drop_date}")

#=============================================================================
# SPECIFIED FUNCTIONS
#=============================================================================
def clean_prices(price_strings): #turns lists of strings into floats
    """ 
    Create a new list of prices as floats. 

    Parameters: 
        price_strings(list): A list of price strings. 

    Returns: 
        (list): A new list of prices as floats. 
    """
    # Creating list to hold prices
    clean_price_floats = []
    # Loop to convert each price string to float
    for n in price_strings:
        clean_string = n.replace("$", "")
        clean_float = float(clean_string)
        clean_price_floats.append(clean_float)
    
    return clean_price_floats

def summarize_prices(prices): #quickly finds the minimum, maximum, and average prices in a list
    """
    Calculate summary information for a list of prices.

    Parameters:
        prices(list): a list of stock prices as floats.

    Returns:
        (tuple): a tuple containing the minimum price, maximum price, and average price.
    """
    # This finds prices smallest to largest in function
    minimum_price = min(prices)
    maximum_price = max(prices)
    # Finds average for total prices
    average_price = sum(prices) / len(prices)

    return minimum_price, maximum_price, average_price

def plot_prices(dates, high_prices, low_prices, volumes, company_name): #plots three graphs over time, two for high and low prices and one for daily trading volume
    """ 
    Plot daily high and low prices and trading volume for a company. 

    Parameters: 
        dates(list): A list of trading dates. 
        high_prices(list): A list of daily high prices. 
        low_prices(list): A list of daily low prices. 
        volumes(list): A list of daily trading volumes in shares. 
        company_name(str): The name of the company. 
    """
    # This is to show 10 date labels on the x-axis
    step = max(1, len(dates) // 10)
    tick_dates = dates[::step]
    # Creates figure to stack 2 plots
    fig, axes = plt.subplots(2, 1)


    # Formatting the top plot, high and low daily prices
    axes[0].plot(dates, high_prices, label="Daily High")
    axes[0].plot(dates, low_prices, label="Daily Low")

    axes[0].set_xlabel("Trading Date")
    axes[0].set_ylabel("Price ($)")
    axes[0].set_title(f"{company_name} Daily High and Low Prices")
    axes[0].set_xticks(tick_dates, labels = tick_dates, rotation = 45)

    axes[0].legend()

    #============================
    # Formatting the bottom plot, daily trading volume
    axes[1].plot(dates, volumes)

    axes[1].set_xlabel("Trading Date")
    axes[1].set_ylabel("Volume (Shares)")
    axes[1].set_title(f"{company_name} Daily Trading Volume")
    axes[1].set_xticks(tick_dates, labels = tick_dates, rotation = 45)

    plt.tight_layout()
    plt.show()

def read_stock_file(filename): #Turns csv data into a dictionary - open function to see the contents of dictionary
    """
    Read five years of historical stock data from a Nasdaq CSV file.

    Parameters:
        filename(str): The name of the CSV file to read.

    Returns:
        (dict): A dictionary containing lists for the keys 'date', 'close', 'volume', 'open', 'high', and 'low', with the following structure: 
            {'date': [...], 
             'close': [...], 
             'volume': [...], 
             'open': [...], 
             'high': [...], 
             'low': [...]
            }
    """
    # Creating empty lists for each column
    stock = {"date": [],
             "close": [],
             "volume": [],
             "open": [],
             "high": [],
             "low": []}

    # Opening the CSV file
    with open(f"{filename}", newline="") as infile:
        csv_in = csv.DictReader(infile)
        # Running through the file
        for row in csv_in:
            stock["date"].append(row["Date"])

            stock["volume"].append(int(row["Volume"]))

            stock["close"].append(row["Close/Last"])

            stock["open"].append(row["Open"])

            stock["high"].append(row["High"])       

            stock["low"].append(row["Low"])
    # These lines convert the price strings to floats
    stock["close"] = clean_prices(stock["close"])
    stock["open"] = clean_prices(stock["open"])
    stock["high"] = clean_prices(stock["high"])
    stock["low"] = clean_prices(stock["low"])
    
    return stock
        
def calculate_statistics(stock): #quickly gives data that we would find interesting about a dictionary of stock data
    """ 
    Calculate summary statistics for five years of historical stock data. 

    Parameters: 
        stock(dict): A dictionary containing five years of historical stock data. This is the dictionary returned by the read_stock_file() function. 

    Returns: 
        (dict): A dictionary containing the following key-value pairs: 
            - 'lowest_close': Lowest closing price as a float. 
            - 'lowest_date': Date of the lowest closing price as a str. 
            - 'highest_close': Highest closing price as a float. 
            - 'highest_date': Date of the highest closing price as a str. 
            - 'average_close': Average closing price as a float. 
            - 'average_volume': Average daily trading volume as an int
    """
    # Creating dictionaries
    stats = {"lowest_close": "",
             "lowest_date": "",
             "highest_close": "",
             "highest_date": "",
             "average_close": "",
             "average_volume": ""}
    # This line grabs price summary for closing prices
    # Min, max, average
    price_summary = summarize_prices(stock["close"])

    # Rounds the lowest close, then finds its position
    # This is to look up the matching date
    stats["lowest_close"] = round(price_summary[0], 2)
    index = stock["close"].index(price_summary[0])
    stats["lowest_date"] = stock["date"][index]

    # Rounds the highest close, finds position
    # Looks up matching date (same as lowest)
    stats["highest_close"] = round(price_summary[1],2)
    index = stock["close"].index(price_summary[1])
    stats["highest_date"] = stock["date"][index]

    # Average closing price (rounded to 2 dec)
    stats["average_close"] = round(price_summary[2], 2)

    # Reusing price summary for volumes
    price_summary = summarize_prices(stock["volume"])
    stats["average_volume"] = round(price_summary[2])

    return stats

def calculate_percent_changes(prices): #quickly gives an array containing the day to day percent change in stock prices
    """ 
    Calculate the percentage changes between consecutive stock prices. 
    
    Parameters: 
        prices(list): A list of stock prices in chronological order, from oldest to newest. 

    Returns: 
        (numpy.ndarray): An array containing the percentage changes between consecutive stock prices. 
    """

    # Variables for previous prices, includes all prices except last
    prev_prices = np.array(prices)
    prev_prices = np.delete(prev_prices, len(prev_prices) - 1)

    # Variables for current prices, includes all but first
    current_prices = np.array(prices)
    current_prices = np.delete(prices, 0)

    # Percent change calculation
    perc_change = ((current_prices - prev_prices) / prev_prices) * 100

    return perc_change

def find_largest_price_change(stock): #searches the array returned by calc_perc_change for the highest and lowest perc change
    """
    Find the largest daily percentage increase and decrease in closing price.

    Parameters:
        stock(dict): A dictionary containing five years of historical stock data. This is the dictionary returned by the read_stock_file() function.

    Returns:
        (tuple): A tuple containing the following four values in order:
            - rise_date (str): Date of the largest percentage increase.
            - rise_value (float): Largest percentage increase.
            - drop_date (str): Date of the largest percentage decrease.
            - drop_value (float): Largest percentage decrease.
    """
    # These 3 lines reverse the order of lists to oldest to first
    # This is done to make the order correct for percent changes
    prices = stock["close"][::-1]
    dates = stock["date"][::-1]
    perc_change = calculate_percent_changes(prices)

    # Creating variables for the tuple return of the largest move day in closing price
    rise_date = str(dates[np.argmax(perc_change) + 1])
    rise_value = float(np.max(perc_change))
    drop_date = str(dates[np.argmin(perc_change) + 1])
    drop_value = float(np.min(perc_change))

    return (rise_date, rise_value, drop_date, drop_value)



#=============================================================================
# OPEN-ENDED FUNCTIONS
#=============================================================================
def count_up_days(stock): #counts how many trading days the closing price is higher than the previous trading day
    prices = stock["close"]
    # Counter for days counting up
    days = 0

    # Loop to compare each day to the day before
    for n in range(1, len(prices)):
        # Conditional statement for day check
        # If newer price > older price, the stock was greater for that day
        if prices[n - 1] > prices[n]:
            days += 1

    return days

def compare_stock_performance(stock1, stock2, start, end): #returns the percetnage change in each stock, and returns the stock which performed better

    # Checking if dates exist in both of the stocks data, if not it returns none
    if (start not in stock1["date"] or end not in stock1["date"]
            or start not in stock2["date"] or end not in stock2["date"]):
        return None

    # Finding positions of start and end dates for stock 1
    start_index = stock1["date"].index(start)
    end_index = stock1["date"].index(end)

    # Finding positions of start and end dates for stock 2
    start_index2 = stock2["date"].index(start)
    end_index2 = stock2["date"].index(end)

    # Checking if earlier date is larger, if not it returns none
    if start_index <= end_index or start_index2 <= end_index2:
        return None

    # These lines are looking up the closing prices on start and end dates for stock 1
    start_price1 = stock1["close"][start_index]
    end_price1 = stock1["close"][end_index]
    # These lines are looking up the closing prices on start and end dates for stock 2
    start_price2 = stock2["close"][start_index2]
    end_price2 = stock2["close"][end_index2]

    # Calculating percent change
    perc_change1 = ((end_price1 - start_price1) / start_price1) * 100
    perc_change2 = ((end_price2 - start_price2) / start_price2) * 100

    # Conditions for the better performing change
    if perc_change1 > perc_change2:
        winner = 1
    elif perc_change2 > perc_change1:
        winner = 2
    else:
        winner = 0

    return perc_change1, perc_change2, winner






#=============================================================================
# CUSTOM FUNCTION
#=============================================================================
def calculate_investment_value(stock_choice, start, end, investment): #tells you how much money you would have made if you invested
    # Getting filename from ticker
    file = stock_choice + ".csv"
    stock = read_stock_file(file)

    # Finding the positions of starting and ending dates
    start_index = stock["date"].index(start)
    end_index = stock["date"].index(end)

    # Finding closing price on each date
    start_price = stock["close"][start_index]
    end_price = stock["close"][end_index]

    # Investment value calculation
    shares = investment / start_price
    total = shares * end_price
    amount_earned = total - investment

    # Displaying results from calculation
    print(f"Number of shares: ${shares:.5f}")
    print(f"Total value of shares: ${total:.2f}")
    print(f"Total amount earned: ${amount_earned:.2f}")


    


    




#=============================================================================
# MAIN FUNCTION
#=============================================================================
def main():
    """
    The main function for this program. 
    """
    choice = ""

    # Showing start-up menu and list of options
    while choice != "0":
        print_menu()
        choice = input("\nSelect an option (0-3): ")

        # This prompts the user to ender a valid input if one isn't given
        while choice not in ["0", "1", "2", "3", "4"]:
            print("Invalid option.")
            choice = input("Select an option (0-3): ")

        # Conditional statement for option 1
        if choice == "1":

            # Displays available stocks
            print_available_stocks()
            ticker = input("Enter a stock ticker (BA, CEG or TSLA): ").upper()

            # Prompts user to enter a valid ticker
            while ticker not in ["BA", "CEG", "TSLA"]:
                print("Invalid stock ticker.")
                ticker = input("Enter BA, CEG, or TSLA: ").upper()

            # This grabs data for ticker from it's CSV file
            filename = ticker + ".csv"
            stock = read_stock_file(filename)

            # These lines call the functions to get information for the report
            company_name = get_company_name(ticker)
            statistics = calculate_statistics(stock)
            up_days = count_up_days(stock)
            price_changes = find_largest_price_change(stock)

            last_price = stock["close"][0]
            last_date = stock["date"][0]
            last = (last_price, last_date)

            print_stock_analysis(company_name, last, statistics, up_days, price_changes)

        # Conditional statement for option 2
        elif choice == "2":
            # Plot stock prices and trading volume
            print_available_stocks()
            ticker = input("Enter a stock ticker (BA, CEG or TSLA): ").upper()

            # Prompts user to enter a valid ticker
            while ticker not in ["BA", "CEG", "TSLA"]:
                print("Invalid stock ticker.")
                ticker = input("Enter BA, CEG, or TSLA: ").upper()

            # This grabs data for ticker from it's CSV file
            filename = ticker + ".csv"
            stock = read_stock_file(filename)

            company_name = get_company_name(ticker)

            # Creates plot for ticker that displays information oldest to newest
            plot_prices(
                stock["date"][::-1],
                stock["high"][::-1],
                stock["low"][::-1],
                stock["volume"][::-1],
                company_name
            )

        # Conditional statement for option 3
        elif choice == "3":
            # Compare the performance of two stocks
            print_available_stocks()

            ticker1 = input("Enter the first stock ticker (BA, CEG or TSLA): ").upper()

            # Prompts user to enter a valid ticker
            while ticker1 not in ["BA", "CEG", "TSLA"]:
                print("Invalid stock ticker. Please enter BA, CEG, or TSLA.")
                ticker1 = input("Enter a stock ticker: ").upper()

            # Prompts user to enter a second valid ticker
            ticker2 = input("Enter the second stock ticker (BA, CEG or TSLA): ").upper()
            while ticker2 not in ["BA", "CEG", "TSLA"] or ticker2 == ticker1:

                # Conditions for incorrect ticker
                if ticker2 not in ["BA", "CEG", "TSLA"]:
                    print("Invalid ticker. Please enter BA, CEG, or TSLA.")
                else:
                    print("You must select a different stock ticker.")

                ticker2 = input("Enter the second stock ticker: ").upper()

            # These lines grab data for each ticker
            stock1 = read_stock_file(ticker1 + ".csv")
            stock2 = read_stock_file(ticker2 + ".csv")

            starting_date = input("Enter the start date (MM/DD/YYYY): ")

            # Conditions if starting date is not included in both stocks
            while (starting_date not in stock1["date"]
                   or starting_date not in stock2["date"]):
                print("Invalid start date.")
                starting_date = input("Enter the start date (MM/DD/YYYY): ")
            starting_index = stock1["date"].index(starting_date)

            # Setting valid dates to false, will be true if conditions are met
            valid_dates = False

            while not valid_dates:
                ending_date = input("Enter the end date (MM/DD/YYYY): ")

                # Condition for ending date not being in each stock
                if (ending_date not in stock1["date"]
                        or ending_date not in stock2["date"]):
                    print("Invalid end date.")
                else:
                    ending_index = stock1["date"].index(ending_date)
                    # Statement to indicate ending index must be smaller than the starting index
                    # If it is, valid dates is set to true
                    if starting_index <= ending_index:
                        print("Invalid end date.")
                    else:
                        valid_dates = True

            # Calculate stock's % change, indicates which one does better
            change1, change2, winner = compare_stock_performance(
                stock1, stock2, starting_date, ending_date)

            # Displaying results
            print("STOCK PERFORMANCE COMPARISON")
            print("=" * 45)
            print(f"Period: {starting_date} to {ending_date}")
            print(f"{ticker1}: {change1:.2f}%")
            print(f"{ticker2}: {change2:.2f}%")

            # Displaying results for winning stock performance
            if winner == 1:
                print(f"{ticker1} had the better performance during this period.")
            elif winner == 2:
                print(f"{ticker2} had the better performance during this period.")
            else:
                print("Both stocks had the same performance during this period.")

        # Conditions for choice 4 (custom function)
        elif choice == "4":
            stock_choice = input("Enter the stock you invested in: ")
            start = input("Enter the date you invested: ")
            end = input("Enter the ending date you want to consider: ")
            investment = float(input("Enter the amount that you invested: $"))
            calculate_investment_value(stock_choice, start, end, investment)

    print("\nExiting Stock Market Data Analyzer.")
#=============================================================================
# MAIN PROGRAM
#=============================================================================
if __name__ == "__main__":
    main()

    
