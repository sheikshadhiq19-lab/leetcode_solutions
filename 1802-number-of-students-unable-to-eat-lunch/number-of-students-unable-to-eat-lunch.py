class Solution(object):
    def countStudents(self, students, sandwiches):
        while sandwiches:
            if sandwiches[0]==students[0]:
                sandwiches.pop(0)
                students.pop(0)
            else:
                students.append(students.pop(0)) 
            if not students :
                return 0
            if all(x == students[0] for x in students):
                if students[0] != sandwiches[0]:
                    return len(students)
        return 0
        