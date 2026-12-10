Course Application System (CAS) Installation

## Prerequisites
### Requirements:
	-	Git
	-	Visual Studio Code
	-	Supported Development Environments:
		o	macOS: Local Python and MySQL installation
		o	Windows: Windows Subsystems for Linux (WSL 2), Ubuntu, Docker Desktop, and the VS Code Dev Containers extension.
### Python:
	-	macOS: Python 3.11 must be installed locally. Newer versions may cause dependency installation issues.
	-	Windows: Python is provided by the Dev Container; separate installations are unnecessary.

## macOS Installation (Local Setup)
This section will run Python and MySQL directly on a Mac
1.	Install Python 3.11
-	If you don’t have Python at all or have a never version, install 3.11 using homebrew:
	o	brew install python@3.11
-	Verify the installation:
	o	python3.11 --version

The output should show Python 3.11


2.	Clone the repository:
Open Visual Studio Code, then select Terminal  New Terminal. Navigate to the directory where you want to store the project, then clone the repository:
o	git clone https://github.com/BCStudentSoftwareDevTeam/cas.git 
o	cd cas

You can also use the Clone Git Repository option on the Visual Studio welcome screen.


3.	Create and activate a virtual environment
This virtual environment (venv) keeps the project’s Python dependencies separate from other Python installs on your system
	Create the environment:
	o	python3.11 -m venv venv
	Activate it
	o	source venv/bin/activate

You should see (venv) at thebeginning fo your terminal prompt. This indicates that the virtual environment is active,

4.	Install Python dependencies                                                                                                     
Install the packages listed in the project’s requirement file:
o	Python -m pip install -r requirements.txt
If dependency installation fails, consult the macOS troubleshooting section.


5.	Install and Configure MySQL
CAS requires a local MySQL database.

If MySQL is not already installed:

    Install MySQL using Homebrew:
o	brew install mysql

	Start the MySQL service:
o	brew services start mysql

	If this is your first installation, run:
o	mysql_secure_installation

	Follow the prompts to configure MySQL install

If MySQL is already installed
	Make sure the service is running before continuing

	Connect to MySQL
	o	mysql -u root -p

	If you can’t find the mysql command in terminal, try:
	o	/usr/local/mysql/bin/mysql -u root -p


6.	Create the CAS database and user
CAS expects a database named cas and a MySQL user named cas_user. The database connection settings are defined in app/dbConfig.yaml.

After Creating to MySQL as root, execute:
o	CREATE DATABASE cas;
o	CREATE USER 'cas_user'@'localhost' IDENTIFIED BY 'password';
o	GRANT ALL PRIVILEGES ON cas.* TO 'cas_user'@'localhost';
o	FLUSH PRIVILEGES;
o	EXIT;
Thess credentials must match the values in app/dbConfig.yaml. They are intended for local development.

7.	Initialize the database
From the project’s root directory, create the data directory:
	o	mkdir data
      
 Then initialize the database:
	o	python create_db.py

This initializes the database tables and adds sample data for local development.
               
Note: This setup uses sample data rather than the production database imported by the Dev Container installation

8.	Run CAS
Make sure your virtual environment is active, then start the application:
	o	python app.py

Open the following address in your browser:
	o	https://localhost:8080

When using the sample-data setup, the application automatically logs you in as the administrator account heggens.

Running CAS after the initial installation
Whenever you return to the project:

1.	Open the project directory in Visual Studio Code.
2.	Open a terminal
3.	Activate the virtual environment:
	o	source venv/bin/activate

4.	Start the application:
	o	python app.py
You do not need to repeat the database initialization steps.


Windows Installation (Dev Container)

The Windows installation uses Docker and a VS Code Dev Container. The container provides the Python environment, application dependencies, and MySQL database. Direct Python or MySQL installs on Windows are not requires

1.	Install the required software

Install the following:
-	Visual Studio Code
-	Docker Desktop
-	The Dev Containers extension in Visual Studio Code
-	Windows Subsystem for Linux (WSL 2)
-	Ubuntu distribution for WSL

Make sure Docker Desktop is configured to use WSL.

To configure Docker Desktop
1.	Open Settings
2.	Navigate to Resources  WSL Integration
3.	Enable integration with the default WSL distro 
4.	Enable integration with additional distros and then 
5.	Apply all changes

2.	Clone the repository using WSL

Open your Ubuntu terminal through WSL.

Clone the CAS repository with these commands:
-	git clone https://github.com/BCStudentSoftwareDevTeam/cas.git
-	cd cas

If the project needs a specific development branch, switch to that branch before proceeding:
-	devcontainer-build-fixes

Open the project in Visual Studio Code:

- code. 

Make sure the project is opened from the WSL environment rather than directly from the Windows file system

3.	Open the Project in the Dev Container

In Visual Studio Code:
-	Open the Command Palette using Ctrl + Shift + P.
-	Search for Dev Containers: Reopen in Container.
-	Select the command.
-	Wait for Docker to build and start the development environment.

The initial build may take several minutes.
The Dev Container automatically starts the MySQL service and initializes the database using the existing cas.sql database dump.
You should not need to manually create the database, import the SQL file, or run create_db.py.

4.	Verify the Database

Once the Dev Container has finished starting, open a terminal inside the container.

Run the following command:
-	mysql -u cas_user -password -e “SELECT COUNT(*) FROM cas.course”

The command should return a number in the thousands, indicating that the course data was imported successfully.

5.	Run CAS

Start the application:
- python app.py

Open the application in your browser:
- https://localhost:8080

You can also access the application through the forwarded port in Visual Studio Code.

To verify that the database is working correctly:
1.	Select Courses in the application
2.	Choose any available academic term
3.	Confirm that the course table loads with course information

The Windows installation is now complete.

4. Troubleshooting
## macOS Issues 
### Python version problems
•	Verify that Python 3.11 is installed.
•	Use python3.11 when creating the virtual environment.
•	Newer Python versions may cause dependency installation problems.

### MySQL connection errors
•	Make sure the MySQL service is running.
•	Verify that the database and user were created correctly.
•	Check that the credentials match app/dbConfig.yaml.

### Dependency installation failures
•	Verify that the virtual environment is active.
•	Check that Python 3.11 is being used.
•	Review the error message for packages that fail to build.

### Database initialization problems
•	Make sure the data directory exists.
•	If you encounter a duplicate entry for heggens, the sample data may already have been initialized.

### Port 8080 is already in use
•	Another application may be using port 8080.
•	Stop the conflicting application before starting CAS again.



## Windows Issues
#### Docker Desktop will not start
•	Verify that Docker Desktop is installed and running.
•	Make sure WSL 2 and Ubuntu are installed.
•	Check that Docker Desktop has WSL integration enabled.

### Dev Container build failures
•	Verify that Docker Desktop is running.
•	Make sure the repository is opened through WSL.
•	Check the build error messages before attempting additional fixes.

### Database initialization problems
•	Wait for the MySQL service to finish starting.
•	Verify the database using the command in Step 4.
•	Check the Dev Container logs for initialization errors.

### Application connection problems
•	Make sure python app.py is running inside the container.
•	Check that the application port is forwarded in Visual Studio Code.
•	Use HTTP rather than HTTPS when opening the application.
________________________________________
5. Returning to Development 
macOS:
	1.	Open the CAS project in Visual Studio Code.
	2.	Activate the virtual environment:
		source venv/bin/activate
	3.	Start the application:
		python app.py
Windows:
1.	Open the CAS project through WSL in Visual Studio Code.
2.	Reopen the project in the Dev Container if it is not already running.
3.	Open a terminal inside the container.
4.	Start the application:
	python app.py
Both environments should now be ready for development.


