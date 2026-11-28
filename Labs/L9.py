#
# COMP 1701 
# Lab 9
# A. Fedoruk 

PROMPT = "Enter the name of a course to add, or press Enter to finish: "

def get_courses() -> list: 
    """Return a list of courses."""
    course_list = []
    course = input(PROMPT)
    while course.strip() != "":
        course_list.append(course)
        course = input(PROMPT)
    
    if len(course_list) == 0:
        print("no courses added")
    else:
        print(f"{len(course_list)} courses added")
        
    return course_list

def highest(course_list:list) -> str:

def main():
    print(get_courses())

main()