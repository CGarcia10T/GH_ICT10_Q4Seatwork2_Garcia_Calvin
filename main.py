from pyscript import display, document

class addingClassmate:
    def __init__(self, name, section, subject):
        self.name = name
        self.section = section
        self.subject = subject
        
    # is this what introduce() method means?
    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}! My favorite subject is {self.subject}."

previousClassmate = [
    addingClassmate("Jalainie Abdullah", "Topaz", "P.E."),
    addingClassmate("Harmony Yao", "Topaz", "Music"),
    addingClassmate("Ivy Zosa", "Topaz", "TLE"),
    addingClassmate("Skyler Escobar", "Topaz", "TLE"),
    addingClassmate("Phoebe Catimbang", "Topaz", "TLE"),
    ]

# global list
classmates = []


def addClassmate(e):
    output = document.getElementById("output")
    output.innerHTML = ""
    
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value
    
    if name and section and subject:
        # ur adding classmate data here, using append, so it can show in the list
        classmate = addingClassmate(name, section, subject)
        classmates.append(classmate)
        
        display(f"{name} has been added to the list.", target="output")
    else:
        display("Please fill in all the fields.", target="output")


def showList(e):
    output = document.getElementById("output")
    output.innerHTML = ""
    
    if previousClassmate:
        for i in previousClassmate:
            display(i.introduce(), target="output")
    # gets the list from the global variable
    if classmates:
        for i in classmates:
            # for every classmate in the list, it'll call the introduce thingy at the start (this is the message)
            display(i.introduce(), target="output")