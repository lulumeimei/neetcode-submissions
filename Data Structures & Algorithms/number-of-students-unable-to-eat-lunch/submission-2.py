class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        students = deque(students)
        res = len(students)
        for sw in sandwiches:
            total_students = len(students)
            count = 0
            while students[0] != sw and count < total_students:
                temp = students.popleft()
                students.append(temp)
                count+=1
            if count < total_students:
                students.popleft()
                res -= 1
            else:
                break
        return res
                
