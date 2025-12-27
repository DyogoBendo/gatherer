from pydantic import BaseModel

class Contest(BaseModel):
    id: int | None
    title: str    
    def __str__(self):
        return f'<Contest {self.id}, {self.title}>'

class ProblemSet(BaseModel):
    id: int | None
    name: str    
    def __str__(self):
        return f'<ProblemSet {self.id}, {self.name}>'
    
class Problem(BaseModel):
    id: int | None
    title: str
    problemSet: ProblemSet    
    def __str__(self):
        return f"<Problem: {self.id}, {self.title}, {self.problemSet} >"

class ProblemAttempt(BaseModel):    
    problem: Problem
    problemIndex: str
    solved: bool
    wa: int | None
    time: int | None
    def __str__(self):
        return f'<ProblemAttempt: {self.problem}, {self.problemIndex}, {self.solved}, {self.wa}, {self.time}>'

class ContestParticipation(BaseModel):
    contest: Contest    
    problemAttempts: list[ProblemAttempt]    
        
    def __str__(self):        
        s = f"<Participação: {self.contest} ({len(self.problemAttempts)} tentativas) [\n"
        for pa in self.problemAttempts:
            s += str(pa) + '\n'
        s += "]>"
        
        return s