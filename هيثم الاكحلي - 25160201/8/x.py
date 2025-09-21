class Teacher:
    def __init__(self,tname):
        self.tname=tname

    class Subject:
        def __init__(self ,sname,id ):
            self.sname=sname
            self.id=id

        class Teach:
            def __init__(self,teacher,subject,id):
                self.teacher=teacher
                self.subject=subject
                self.id=id

            def show(self):
                print(self.teacher.tname + ',', self.subject.sname+',',self.subject.id)


t=Teacher("Ali")
s=Teacher.Subject("Arabic",132)
te=Teacher.Subject.Teach(t,s,132)
te.show()


