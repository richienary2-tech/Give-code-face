# Give-code-face
##student details
**Name: Richmond Adoteye Kpakpo
**Cohort D
##problem brief
**Brief chosen: Trotro fare estimator: Takes distance in km and checks whether it is peak time, applies a student
discount, and prints the fare.

##How to run main.py:
In the top-right corner of the IDE, click the triangular button to open the terminal and see the expected output. Also, on the IDE menu bar, click View, then click Run to run the program, or you can run python main.py in the terminal of the IDE, which can be accessed through the View command on the menu of the tab

##link to live app
**Link to live app: https://fareway-smart-calculator.lovable.app/

## Table showing test results
**A test table with inputs and the output from the app side by side
|Test case|user name|student | distance| Peak time|    Expected Output                    |     Web App output                      |

| 1       | Nana    | yes    |   10    |  yes     |Nana  your fare with discount: 14.925  |Nana your fare with discount: 14.925     |

| 2       | Jonah   | yes    |   10    |  no      |Jonah  your fare with discount: 24.875 |Jonah  your fare with discount: 24.875   |

| 3       | Baabah  | no     |   10    |  yes     |Baabah your fare with discount: 34.825   |Baabah your fare with no discount: 34.825  |

| 4       | Nii     | no     |   10    |  no      |Nii  your fare with no discount: 45.0  |Nii  your fare with no discount: 45.0    |

| 5       |Korede   | yes    |   0     |  yes     |Distance can not be zero or negative   |Distance can not be zero or negative     |

| 6       |Caleb    | Null   |   5     |  no      |student can not be empty               |please enter all the required information|

|       Python terminal                    |

|Nana, your fare with discount: 14.925     |

|Jonah,  your fare with discount: 24.875   |

|Baabah, your fare with no discount: 34.825|

|Nii,  your fare with no discount: 45.0    |

|Distance can not be zero or negative      |

| Please enter all the required information|

##Reflection Questions
1. **The parts of my code I can still recognise are the error messages that show when a user inputs an invalid value, the four user input fields and the exact fare calculation rates including the discount formula. The part that disappeared is my if, elseif, and else logic, since the frontend hides it behind the calculate button.
2. 
   
3. **No, since both scenarios, thus the app and Python terminal, produced the same results when I tested with the same inputs. The results showed that the app was following the calculations in my Python program.

 
3.** The AI did not add anything I did not ask for since I prompted it to build strictly on my code and not add anything to it. All the features it produced were important since they performed only what the backend needed.

**This app can be used by anyone who boards public transport, mates, and public transport drivers, including Bolt and taxi drivers, to help them estimate the fare to charge passengers and help passengers bid for a discount when needed. I will consider changing the part where the users have to enter if it is peak time and also try to make distance determination automatic since not every user did know the distance of their journey and also include final destinations.



 
