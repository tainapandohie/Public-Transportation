#CNS1001_Project2_2607295_2605781_2609357_2609628-2605053_2111514

Project 2: Final Programming Project
Project Name: RouteFinder Jamaica
Project Type: Python Desktop Application
Course: CNS1001- Contemporary Programming
Institution: University of Technology, Jamaica

Student Information- CNS1001
Taina Pandohie 2607295 - Program Code
Kristoff Bruce 2602809 - Pseudocode
Maurice Allen 2111514 - Flow Charts
Demetri Francis 2605053 - Hierachy Chart
Jahmala Edwards 2605781 - IPO Chart
Adrian Ferron 2609357 - Data Dictionary


Problem Statement

  Public transportation is an important part of daily life for people who depend on buses,
route taxis, and other public passenger services to travel to work, school, appointments, and other
destinations. However, passengers may not always know which routes are available, how much a
journey is likely to cost, or whether an alternative route would be less expensive. When fare and
route information is difficult to find or compare, passengers may spend unnecessary time
planning journeys and may have difficulty budgeting their transportation expenses.

  The proposed Public Transportation Fare Calculator and Route Information System is
intended to address this problem by providing users with an organised way to select a starting
location and destination, view available routes, estimate transportation fares, and compare the
costs of different route options. The system will also maintain a record of previous journeys so
users can review their travel history and refer to earlier fare estimates. The accuracy of its results
will depend on the route and fare information stored and maintained in the program.


Program Description

  This program is called RouteFinder, this is a Python-based transportation application, it is designed to help users plan journeys and check how much the different mode of transportations would charge to reach from where they would like to move from to where they would like to travel to. This program allows the user to find available routes, compare transportation options, and calculating estimated travel fares.

  The program allows users to enter their starting location and destination to view possible routes. It uses a mapping and traffic API to retrieve route information, identify traffic conditions or road blockages, and display alternative routes, including faster and longer options. The application also includes a user account system that allows individuals to create accounts, sign in, and securely access the program. It aims to make travelling easier by helping users identify suitable routes, estimated transportation costs, and make informed travel decisions.
  
  The Main Features of the Program includes:
1. User Registration and Login which this allows new users to create an account, allows existing users to sign in, provides password validation and account security as well as it allows users to reset their passwords.
2. Starting Location and Destination Selection; this allows users to enter their starting location, allows users to enter their desired destination and it also validates user input to ensure required information is provided.
3. Available Route Display; this retrieves available routes between the selected locations displays different route options and provides estimated travel distances and journey durations.
4. Traffic and Road Condition Updates, this uses the Google Maps API to retrieve traffic information, it identifies traffic delays and possible road blockages where it is supported by the API and it helps users identify routes with less traffic.
5. Alternative Route Comparison, this feature allows users to compare faster and longer routes, displays estimated journey times and distances and helps users select the most suitable route.
6. Transportation Fare Calculator, this calculates estimated transportation fares, allows users to compare the costs of different route options and helps users identify more affordable travel options.
7. Previous Journey Records, this maintains records of previous journeys, allows users to review previously selected routes and journey information.
8. User-Friendly Graphical Interface uses CustomTkinter to provide a graphical user interface (GUI) and uses a simple layout with light colours as well as it provides buttons, input fields, and navigation options to make the application easier to use.


   The Flow of the Program
   
  The Overall Flow of the Program; the program follows a structured sequence, beginning with user authentication and continuing through journey planning and fare calculation.
* Start Program - Application launches and displays the main interface.
*  User Authentication - User signs in or creates an account. Password reset is available if needed.
*  Main Menu - User selects the journey planning or previous journeys option.
*  Enter Journey Details - User enters their starting location and destination.
*  Retrieve Route Information - Google Maps API retrieves available routes, distances, estimated times and traffic information.
*  Compare Routes and Calculate Fares - The program compares route options and calculates estimated transportation costs.
*  Display Results - User views route options, traffic conditions, travel times, distances and estimated fares.
*  Save Journey and Continue - Journey information is recorded, and the user can return to the main menu or exit.
  
   Summary of the Program's Operation
   
Overall, RouteFinder operates by collecting information from the user, processing the journey details, retrieving route and traffic information through an external API, and calculating estimated transportation fares.
The program then presents the results in an organized graphical interface, allowing users to compare available routes and choose an option based on travel time, distance, traffic conditions, and estimated cost. Users can also access their previous journey records.
The main objective of RouteFinder is to provide a convenient transportation planning system that helps users make better decisions about their journeys while considering both travel time and transportation expenses.


Programming Concepts Used

In this Project for our group RouteFinder we used the following programming concepts in our code.
Functions - The purpose of the function was to break the program into smaller and reusable sections, in our code we used:

  • def main (): 
  
  • def login(): 
  
  • def create_account(): 
  
  • and other def statements 
  
  Loops - The purpose of the Loops used in our programs is to keep the program running until the user exits or closes the program.
  
  • While Loops 
  
  • And mainloop() was used 
  
  Conditional Statements - This was used to make decisions based on user input and program conditions. Examples used in the program are: 
  
  • If 
  
  • Elif 
  
  • And else 
  
  Variables - This was used to store information temporarily while the program runs. Examples of variables used in the program: 
  
  • Username 
  
  • Password 
  
  • Start_location 
  
  • Destination 
  
  Lists - This was used to store items in one variable such as: 
  
  • List containig available routes and journey information 
  
  Dictionaries - Was used to store information using key-value pairs such as: 
  
  • Dictionaries containing the route details, fares and transportation information. 
  
  User Input - This allows user to enter their login details and journey information, in our program, we used CustomTkinter entry fields and selection controls. 
  
  Output - This displays the information to the user, we used label.configure(), CTklabel, and message displays in our program. 
  
  Exception Handling - This was used to handle errors without unexpectedly stopping the program. In our program, we used try and except.
  
  File or Database Handling - We used this to store the user accounts and previous journey records. We used the SQlite and SQL commands. 
  
  API Integration - We used this to retrieve geographical, routing, and traffic information; we used requests and Google Maps API requests. 
  
  Object-Oriented Programming - We used this to organize the application and its functions into reusable structures; we used classes and objects such as RouteFinderApp.


How to run the program

The Python Version that was used for this project was Python 3.12.

  Step 1: Download Python
  Step 2: Open the Project by opening VSCode, select file and open folder, then select the folder with the RouteFinder Python File, also open the terminal
  Step 3: Required to download the required libraries for this program by entering the command in the terminal, pip install customtkinter requests tkintermapview polyline. Click enter
  Step 4:The program requires a Google Maps API, Therefore you will either create or access a Google Cloud account, Geocoding API and Routes API needs to be enabled, enable billing as well.
  Step 5: After getting the API key search Windows PowerShell in the start windows icon and paste setx GOOGLE_MAPS_API_KEY "Paste the API key obtained from Google Cloud Console", this is used so that whenever in the program GOOGLE_MAPS_API_KEY comes up it auto fills the key and search google maps. after doing so you may then run the program
  Step 6: After the programs run follow the prompts on the screen presented


Libraries used in Program

  The libraries used in the program were:
  
  - Customtkinter which creates the Gui, such as the windows, buttons, input fields, tabs and navigations.
  - Requests - This was used to send HTTP requests to Google Geocoding API and Google Routes API to retrieve location, route and traffic information
  - tkintermapview - This was used to display the map and shows the selected routes, starting point and destination
  - Polyline - used to decode google encoded route polylines into coordinates so routes can be displayed on the map
  - sqlite3 - This was used to create and manage the local database used to store the user accounts and their journey history.
  - hashlib - This is used to secure the users passwords and security PINS
  - Threading - Runs route searches in the background so the graphical interface does not freeze while waiting for the API to respond
  - datetime - RecordsRecords account creation dates and the dates and times of previous journey searches.
  - tkinter.messagebox - This displays error messages, warnings and confirmation messages to users
  - os - This provides operating-system utilities for working with environment variables and configuration.


Manual Testing and Validations are attached to this document with screenshots.

Test Case

 1. Valid Username and Password that meets the requirements
  - Input- Create account using a username with at least 3 characters and a password with at least 8
  - Expected Output- account created successfully
  - Actual Output - Account created successfully, user can select Login
  - Result - "displays Gui screen"
 2. Invalid Username or Password
  - Input- username less than 3 characters and password less than 8
  - Expected Output - a pop up explaining the username and Password requirements.
  - Actual Output- Program rejects the invalid username or password
  - Result - Ok
 3. Set up 4-digit Recovery Pin
  - Input- Create a 4-digit security PIN
  - Expected Output - Security PIN saved successfully
  - Actual Output - 4-didgit security PIN saved
  - Result- Ok
 4. Empty Username
  - Input- Leave the username field empty
  - Expected Output - Display both username and password are required
  - Actual Output -
  - Result - Ok 
 5. Password Recovery
  - Input- Enter Correct Pin and create a new password
  - Expected output- You can now sign in using your new password
  - Actual Output- Program displays the username validation message
  - Result - Ok

 
Challenges and Lessons Learned

Taina Pandohie 2607295

  Developing RouteFinder Jamaica improved my understanding of Python programming, API integration, GUI development, database management and troubleshooting. The challenges taught me the importance of testing, patience, proper configuration and continuous improvement when developing a functional software application. I encountered a challenge when creating and configuring the Google Maps API Key. I had to set up a Google Cloud Console, activating the necessary APIs and ensure the key was correctly entered into the Python Program as if not properly entered it can allow the code to not run. I learned how to create an API key, connect external mapping service to the python program.

Maurice Allen 2111514

  One challenge I faced while creating the flowcharts was remembering the correct symbols and shapes to use for each process. To overcome this, I reviewed flowchart guidelines and checked examples to ensure I was using the appropriate symbols. Another challenge was organizing the flow of the system so that each step connected logically. I addressed this by planning the process before drawing the flowchart. Through this project, I learned the importance of attention to detail, proper planning, and teamwork. I also learned that working with others can help solve problems more effectively and improve the overall quality of the project.

Kristoff Bruce 2602809

  During the development of our bus fare calculator using Python, we faced challenges such as debugging errors, combining different sections of code, and ensuring that all features worked correctly together. We also had to make sure the fare calculations were accurate and that the program was easy for users to navigate. Through teamwork and communication, we were able to identify and solve these problems. This experience taught us the importance of patience, cooperation, problem-solving, and proper planning when working on a programming project as a group. We also learned that testing and reviewing code regularly helps improve the quality and reliability of a program.
  
Jahmala Edwards 2605781

  My task to converting our Public Transportation Fare Calculator and Route Information System idea into an IPO chart, meant I had to figure out how to map multi-stop fare totals, spot the cheapest trip, and catch slip-ups like bad menu picks, matching or unknown spots, dead-end routes, or an empty trip history. 
I solved it by distinguishing what data is entered, what logic based processes should happen in the backend and what is expected to be produced. Using the IPO chart as a design technique tool for this project thought me that by penciling out major project sections into manageable pieces significantly assists with data setup, and the limits of static fare estimates much easier to observe before our source code development stage.



AI Disclosure Statement

CNS1001 – Project 2
Student Name: Taina Pandohie ​
Student ID Number: 2607295________
 
Disclosure Question

1. Name & Version of the AI Tool(s)

ChatGPT (GPT-6)

1. Shareable Conversation Link(s)

https://chatgpt.com/share/6b123cfd-00f0-83e9-bc80-da0268a38877?ogimg=plain

1. How did you use the tool? (Check all that apply)

[ ] Brainstorming: Finding real-world examples or triggers of public sector drivers. 
 

[] Structuring: Setting up the layout or editing headings for professional scanability.
 

[ ] Drafting: Generating early textual drafts or text summaries. 
 

[ ] Reviewing: Checking grammar, tone, or evaluating my indicators against SMART criteria. 
 

[ ✔️] Other: (Please specify) - I used ChatGPT to provide clear instructions on how to apply Google Maps API key to our program without exposing the key

1. Provide a sample prompt you used

“For the transportation project where should I put the Google Maps api key and show and example.”

1. Student Confirmation Statement

I confirm that while AI was used for document confirmation, I have personally verified the facts, critically reviewed the content and ensured that the final submission reflects my own understanding. I have also double check with other sources to match the information that was provided is true.


Taina Pandohie

Declaration of Authorship


FACULTY: Faculty of Engineering and Computing

School /Department: SCIT / UTECH

Course Code & Title: Contemporary Programming CNS1001

Submitted To: Wayne Thompson

Submitted By: Taina Pandohie

ID Number: 2607295

Address: 86 Seaview Gardens Phase 2, Kingston 11

Phone Number: 6582190315

Date of Submission: December 4, 2026

Title of Assignment: Project 2: Final Programming Project

Declaration: 1 certify that I am the author of this paper and that any assistance I received in its preparation is fully
acknowledged and disclosed in the paper. I have alsocited all sources from which I used visuals, data, ideas or words, either
quoted directly or paraphrased. I also certify that this paper was prepared by me specifically for this course. I also understand
that agrade will not be assigned without the submission of this agreement.
Student 's Signature: T.Pandohie


Maurice Allen

Declaration of Authorship


FACULTY: FENC

School /Department: SCIT

Course Code & Title: Contemporary Programming CNS1001

Submitted To: Wayne Thompson

Submitted By: Maurice Allen

ID Number: 2111514

Address: 12 Eltham Boulevard Eltham Park Spanish Town St.Catherine

Phone Number: 8768449193

Date of Submission: December 4, 2026

Title of Assignment: Project 2: Final Programming Project

Declaration: 1 certify that I am the author of this paper and that any assistance I received in its preparation is fully
acknowledged and disclosed in the paper. I have alsocited all sources from which I used visuals, data, ideas or words, either
quoted directly or paraphrased. I also certify that this paper was prepared by me specifically for this course. I also understand
that agrade will not be assigned without the submission of this agreement.
Student 's Signature: M.Allen


Kristoff Bruce

Declaration of Authorship


FACULTY: FENC

School /Department: SCIT

Course Code & Title: Contemporary Programming CNS1001

Submitted To: Wayne Thompson

Submitted By: Kristoff Bruce

ID Number: 2609357

Address: Melrose Mews, Mandeville, Manchester

Phone Number: 8768423173

Date of Submission: December 4, 2026

Title of Assignment: Project 2: Final Programming Project

Declaration: 1 certify that I am the author of this paper and that any assistance I received in its preparation is fully
acknowledged and disclosed in the paper. I have alsocited all sources from which I used visuals, data, ideas or words, either
quoted directly or paraphrased. I also certify that this paper was prepared by me specifically for this course. I also understand
that agrade will not be assigned without the submission of this agreement.
Student 's Signature: K.Bruce


Jahmala Edwards

Declaration of Authorship


FACULTY: FENC

School /Department: SCIT

Course Code & Title: Contemporary Programming CNS1001

Submitted To: Wayne Thompson

Submitted By: Jahmala Edwards

ID Number: 2605781

Address: 

Phone Number: 8765243801

Date of Submission: December 4, 2026

Title of Assignment: Project 2: Final Programming Project

Declaration: 1 certify that I am the author of this paper and that any assistance I received in its preparation is fully
acknowledged and disclosed in the paper. I have alsocited all sources from which I used visuals, data, ideas or words, either
quoted directly or paraphrased. I also certify that this paper was prepared by me specifically for this course. I also understand
that agrade will not be assigned without the submission of this agreement.
Student 's Signature: J.Edwards


Demetri Francis

Declaration of Authorship


FACULTY: FENC

School /Department: SCIT

Course Code & Title: Contemporary Programming CNS1001

Submitted To: Wayne Thompson

Submitted By: Demetri Francis

ID Number: 2605053

Address: 26 Marina Drive

Phone Number: 8768122520

Date of Submission: December 4, 2026

Title of Assignment: Project 2: Final Programming Project

Declaration: 1 certify that I am the author of this paper and that any assistance I received in its preparation is fully
acknowledged and disclosed in the paper. I have alsocited all sources from which I used visuals, data, ideas or words, either
quoted directly or paraphrased. I also certify that this paper was prepared by me specifically for this course. I also understand
that agrade will not be assigned without the submission of this agreement.
Student 's Signature: D.Francis


Adrian Ferron

Declaration of Authorship


FACULTY: FENC

School /Department: SCIT

Course Code & Title: Contemporary Programming CNS1001

Submitted To: Wayne Thompson

Submitted By: Adrian Ferron

ID Number: 2609628

Address: 

Phone Number: 8763727532

Date of Submission: December 4, 2026

Title of Assignment: Project 2: Final Programming Project

Declaration: 1 certify that I am the author of this paper and that any assistance I received in its preparation is fully
acknowledged and disclosed in the paper. I have alsocited all sources from which I used visuals, data, ideas or words, either
quoted directly or paraphrased. I also certify that this paper was prepared by me specifically for this course. I also understand
that agrade will not be assigned without the submission of this agreement.
Student 's Signature: A.Ferron



Member Contribution Report

 Each member was assigned with a specific task, we each contributed to the development and documentation of the project as well as developing and reviewing the Test Plan to ensure the program functions correctly. The responsibilities were divided as follows:
 
 Hierarchy Chart- Demetri Francis

 IPO Chart- Jahmala Edwards

 Pseudocode and Python Source Code- Taina Pandohie & Kristoff Bruce

 Flowcharts- Maurice Allen

 Data Dictionary- Adrian Ferron
