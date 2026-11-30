# ------------------------------------------------------------------ #
# Title: Assignment07
# Desc: Course registration using inheritance and class properties
# Change Log: (Who, When, What)
# RRoot, 1/1/2030, Created starter script
# RRoot,1.2.2030,Converted dictionary rows to student class objects.
# RRoot,1.3.2030,Added properties and private attributes
# RRoot,1.4.2030,Added Inheritance
# MoriahTillman, 11/27/2026, changed script using labs and A06
# ------------------------------------------------------------------ #
import json

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:
    1. Register a Student for a Course.
    2. Show current data.
    3. Save data to a file.
    4. Exit the program.
-----------------------------------------
'''
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables
students: list = [] # a table of student data
menu_choice: str = ''


# Data classes: Person
class Person:
    """Represents a person with a first and last name."""
    def __init__(self, first_name: str = '', last_name: str = ''):
        """Adds first_name and last_name properties to the constructor"""
        self.first_name = first_name
        self.last_name = last_name

    @property
    def first_name(self):
        """return first name"""
        return self.__first_name.title() # formatting code

    @first_name.setter
    def first_name(self, value: str):
        """Validate the student's first name."""
        if value == '' or value.isalpha():
            self.__first_name = value
        else:
            raise ValueError(
                "The first name should not be blank."
            )

    @property
    def last_name(self):
        """return last name"""
        return self.__last_name.title()

    @last_name.setter
    def last_name(self, value: str):
        """Validate and store the last name."""
        if value == '' or value.isalpha():
            self.__last_name = value
        else:
            raise ValueError(
                "The last name should contain only letters."
            )

    def __str__(self):
        return f'{self.first_name},{self.last_name}'


class Student(Person):
    """Represents a Student class who inherits from the Person class"""

    def __init__(self, first_name: str = '', last_name: str = '',
                 course_name: str = ''):
        """
        Call to Person constructor and pass to first_name and last_name
         data
         """
        super().__init__(first_name=first_name, last_name=last_name)
        self.course_name = course_name

    @property
    def course_name(self):
        """Getter for course_name"""
        return self.__course_name

    @course_name.setter
    def course_name(self, value: str):
        """Validate and store the course name."""
        if isinstance(value, str):
            self.__course_name = value
        else:
            raise ValueError("The course name should not be blank.")

    def __str__(self):
        """Overrides the __str__() method to return the Student data"""
        return f'{super().__str__()},{self.course_name}'


# Processing class -------------------------------------------------- #
class FileProcessor:
    """Load JSON dictionaries and convert them into Student objects."""

    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        """Read student records from a JSON file."""
        file = None

        try:
            file = open(file_name, 'r')
            json_students = json.load(file)
            for row in json_students:
                student = Student(first_name=row['FirstName'],
                                  last_name=row['LastName'],
                                  course_name=row['CourseName'])
                student_data.append(student)
        except Exception as e:
            IO.output_error_messages(
                'Error: There was a problem reading the file.', e
            )
        finally:
            if file is not None and not file.closed:
                file.close()
        return student_data

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """Convert Student objects into dictionaries and save as JSON"""
        file = None
        try:
            json_students = []
            for student in student_data:
                row = {'FirstName': student.first_name,
                       'LastName': student.last_name,
                       'CourseName': student.course_name}
                json_students.append(row)
            file = open(file_name, 'w')
            json.dump(json_students, file, indent=2)
            print('The following data was saved to file!')
            IO.output_student_courses(student_data)
        except Exception as e:
            IO.output_error_messages(
                'Error: There was a problem writing to the file.', e)
        finally:
            if file is not None and not file.closed:
                file.close()


# Presentation class ------------------------------------------------ #
class IO:
    """
    A collection of presentation layer functions that manage user input and output

    ChangeLog: (Who, When, What)
    RRoot,1.1.2030,Created Class
    RRoot,1.2.2030,Added menu output and input functions
    RRoot,1.3.2030,Added a function to display the data
    RRoot,1.4.2030,Added a function to display custom error messages
    Moriah Tillman, 11/27/2026, modified script
        """

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """error handling"""
        print(message, end='\n\n')
        if error is not None:
            print('-- Technical Error Message --')
            print(error, type(error), sep='\n')

    @staticmethod
    def output_menu(menu: str):
        """Display menu"""
        print()
        print(menu)
        print()

    @staticmethod # Menu Choice
    def input_menu_choice():
        """Get and validate choice"""
        choice = input('Enter your menu choice number: ')
        if choice not in ('1', '2', '3', '4'):
            IO.output_error_messages(
                'Please choose only 1, 2, 3, or 4.'
            )

        return choice

    @staticmethod
    def output_student_courses(student_data: list):
        """Display current data"""
        print('-' * 50)
        for student in student_data:
            print(student)  # Calls Student.__str__()
        print('-' * 50)

    @staticmethod # get input
    def input_student_data(student_data: list):
        """ This function gets the first name, last name, and course from the user
            :return: None
        """
        try:
            first_name = input(
                "Please, enter the student's first name: "
            )
            if first_name.strip() == "":
                raise ValueError("The first name should not be empty.")
            if not first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")

            last_name = input(
                "Please, enter the student's last name: "
            )

            if last_name.strip() == "":
                raise ValueError("The last name cannot be blank.")

            if not last_name.isalpha():
                raise ValueError("The last name should not contain numbers")

            course_name = input(
                "Please enter the course's name: "
            )
            if course_name.strip() == "":
                raise ValueError("The course name should not be empty.")

            student = Student(first_name=first_name,
                              last_name=last_name,
                              course_name=course_name)
            student_data.append(student)
            print(f'You have registered {student.first_name} '
                  f'{student.last_name} for {student.course_name}.')
        except ValueError as e:
            IO.output_error_messages('Please check the entered data.', e)
        except Exception as e:
            IO.output_error_messages('Error: Invalid student data.', e)
        return student_data

# End of function definitions


# Main Body ------------------------------------------------------ #

if __name__ == '__main__':
    students = FileProcessor.read_data_from_file(FILE_NAME, students)

    while True:
        IO.output_menu(MENU)
        menu_choice = IO.input_menu_choice()

        if menu_choice == '1':
            students = IO.input_student_data(students)
        elif menu_choice == '2':
            IO.output_student_courses(students)
        elif menu_choice == '3':
            FileProcessor.write_data_to_file(FILE_NAME, students)
        elif menu_choice == '4':
            break

    print('Program Ended')
