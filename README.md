Course Application System (CAS) Installation

## Prerequisites
### Requirements:
- Git
- Visual Studio Code
- Supported Development Environments:
	macOS: Local Python and MySQL installation
	Windows: Windows Subsystems for Linux (WSL 2), Ubuntu, Docker Desktop, and the VS Code Dev Containers extension.
Python: CAS currently uses Python 3.11 for mac, as newer versions break the install. You can use never versions of Python if you’re using Windows.

## macOS Installation (Local Setup)
This section will run Python and MySQL directly on a Mac
1.	Install Python 3.11
If you don’t have Python at all or have a never version, install 3.11 using homebrew:
- brew install python@3.11
Verify the installation:
- python3.11 --version

The output should show Python 3.11


2.	Clone the repository
Open Visual Studio, then select Terminal  New Terminal. Navigate to the directory where you want to store the project, then clone the repository:
- git clone https://github.com/BCStudentSoftwareDevTeam/cas.git (You can also click “Clone Git Repository on the main page and it works the same way)
- cd cas

3.	Create and activate a virtual environment
This virtual environment (venv) keeps the project’s Python dependencies separate from other Python installs on your system

Create the environment:
- python3.11 -m venv venv

Activate it
- source venv/bin/activate

You should see (venv) at the beginning of your terminal prompt like in bscr. The virtual environment is now active

4.	Install Python dependencies                                                                                                     
Install the packages listed in the project’s requirement file:
- pip install -r requirements.txt


5.	Install and Configure MySQL
Install MySQL using Homebrew:
- brew install mysql

Start MySQL:
- brew services start mysql

If this is your firs time install, run:
- mysql_secure_installation

Follow the prompts to configure MySQL install, then connect to MySQL:
- mysql -u root -p

If you can’t find the mysql command in terminal, try:
- /usr/local/mysql/bin/mysql -u root -p


6.	Create the CAS database and user
CAS expects a database named cas and a MySQL user named cas_user. The database connection settings are defined in app/dbConfig.yaml.

After Creating to MySQL as root, execute:
- CREATE DATABASE cas;
- CREATE USER 'cas_user'@'localhost' IDENTIFIED BY 'password';
- GRANT ALL PRIVILEGES ON cas.* TO 'cas_user'@'localhost';
- FLUSH PRIVILEGES;
- EXIT;
Thess credentials must match the values in app/dbCOnfig.yaml. They are intended for local development.

7.	Initialize the database
From the project’s root directory, create the data directory:
- mkdir data
      
Then initialize the database:
- python create_db.py

This initializes the database tables and adds sample data for local development.
Note: This setup uses sample data rather than the production database used by the  
Dev Container installation

## Run CAS
Make sure your virtual environment is active, then start the application:
- python app.py
Open the following address in your browser:
- http://localhost:8080

When using the sample-data setup, the application automatically logs you in as the 
dministrator account heggens.

## Running CAS after the initial installation 
Whenever you return to the project:
1.	Open the project directory in Visual Studio Code.
2.	Open a terminal
3.	Activate the virtual environment:
- source venv/bin/activate
4.	Start the application:
- python app.py

