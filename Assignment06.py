# ------------------------------------------------------------------------ #
# Title: Assignment06
# Desc: This assignment demonstrates using functions, \
# classes & separation of concerns patterns.
# Change Log: (Who, When, What)
# Radha Mehta, 08/19/2025, Creating a code using functions and classes
# Radha Mehta 08/20/2025, Added document string
# ------------------------------------------------------------------------ #

import json

# Define the Data Constants
MENU: str = '''
------ Course Registration Program ------
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
FILE_NAME: str = 'Enrollments.json'

# Define the Data Variables
menu_choice:str = ''
students:list = []

class FileProcessor:
    '''
    This is the class that handles the file operations like reading and writing.
    '''

    @staticmethod
    def read_data_from_file(file_name:str, student_data: list):
        '''
        This is to read the data already exsisting in the file and if the file doesnt exist it will create it.
        :param file_name: the name of the file created
        :param student_data: all the students registered and their details
        :return: student_data
        '''
        try:
            file = open(file_name, 'r')
            student_data = json.load(file)
        except FileNotFoundError as e:
            IO.output_error_messages('File not found.', e)
            print('Creating a new file since it does not exist...')
            file = open(file_name, 'w')
            json.dump(student_data, file, indent=4)
        # Catch All exception
        except Exception as e:
            IO.output_error_messages('Unexpected error', e)
        # closing the file after all is done
        finally:
            if not file.closed:
                file.close()

        return student_data

    @staticmethod
    def write_data_to_file(file_name:str, student_data: list):
        '''
        This is to write the data already exsisting in the file
        :param file_name: name of the file (Enrollments.json)
        :param student_data: students registered and their details
        '''
        try:
            file = open(file_name, "w")
            json.dump(student_data, file, indent=4)
            file.close()
        # Catch All exception:
        except Exception as e:
            IO.output_error_messages('Unexpected error', e)

        finally:
            if not file.closed:
                file.close()


class IO:
    '''
    This is the class that handles IO operations
    '''
    @staticmethod
    def output_menu(menu: str):
        print(menu)

    @staticmethod
    def input_menu_choice() -> str:
        return input("What would you like to do: ")

    @staticmethod
    def input_student_data(student_data: list):
        '''
        Takes all details from user
        :param student_data: stores it in student_data
        :return: student_data
        '''
        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError('First name must be alphabetic.')
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError('Last name must be alphabetic.')
            course_name = input("Please enter the name of the course: ")
            student_data = {'first_name': student_first_name, 'last_name':\
                student_last_name, 'course': course_name}
            #students.append(student_data)
        except ValueError as e:
            IO.output_error_messages(e)

        return student_data

    @staticmethod
    def output_student_data(student_data: list):
        '''
        Displays all data from user
        :param student_data: list of student data
        '''
        print("-" * 50)
        for row in student_data:
            print(f"{row['first_name']}, {row['last_name']}, {row['course']}")
        print("-" * 50)

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        '''
        All the errors that might occur during the program.
        :param message: the error message
        :param error: what the error is
        '''
        print(message)
        if error is not None:
            print('-- More Information --')
            print(error, error.__doc__, type(error), sep='\n')


students = FileProcessor.read_data_from_file(file_name=FILE_NAME, student_data=students)

while True:

    IO.output_menu(menu=MENU)

    menu_choice = IO.input_menu_choice()

    if menu_choice == "1":
        students.append(IO.input_student_data(student_data=students))
        continue
    elif menu_choice == "2":
        print("The current data is:")
        IO.output_student_data(student_data=students)
        continue
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_data=students)
        print("This data is being saved to the file:")
        IO.output_student_data(student_data=students)
        continue
    elif menu_choice == "4":
        break
    else:
        print("Please, only choose from options 1-4")

print('Program Ended')



