# CIS-105-FInal - README documenting bug fixes and new features

Keystone coffee supply



What the program does

The program keeps track of customer orders for Keystone Coffee Supply. It calculates the order totals, it applies discounts to loyalty members, adds the sales tax, displays the shipping information, and checks which products are running low on inventory.



How to run it

Download the order_tracker.py file.
Open the file in Visual Studio Code.
To run the program you type in python order_tracker.py in the terminal



Bugs I found and fixed

I first saw that the loyalty discount was being added to the customers total instead of being subtracted.
Second I noticed the average order value was incorrect because the program was dividing by one less than the actual number of orders.
Then the program would crash because the word address was spelled incorrectly.
The final bug I fixed was the inventory loop was skipping the last item which would cause the program to miss the French Press that needed to be reordered


What I Changed

I created a function called calculate_total that calculates the total for each order, including the discount and sales tax. I also changed some of the variable names to make the program easier to read and understand. And I finally added a function called find_orders that allows someone to search for a customer by their full name or part of their name.
