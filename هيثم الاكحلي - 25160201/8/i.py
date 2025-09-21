class Teacher:
    def __init__(self,tname):
        self.tname=tname

class Subject:
    def __init__(self,sname,id):
        self.sname=sname
        self.id=id

class Teach(Teacher,Subject):
    def __init__(self, tname,sname,id):
        super().__init__(tname)
        Subject.__init__(self,sname,id)


Teacher1=Teach('Ali','Arabic',132)
print(Teacher1.tname+',',Teacher1.sname+',',Teacher1.id)