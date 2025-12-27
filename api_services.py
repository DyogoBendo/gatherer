API_URL = "http://192.168.0.4:8080"
from domain import ProblemSet, Problem, Contest
import requests

def getContestByTitle(title: str) -> Contest:
    params = {
        "title": title
    }
    
    u = f"{API_URL}/contest"
    print(u)
    data = requests.get(url=f"{API_URL}/contest", params=params).json()    
    if len(data) == 0:
        return Contest(id=None, title=title)    
    return Contest(**data[0])

def getProblemSetByName(name: str) -> ProblemSet:
    params = {
        "name": name
    }
    data = requests.get(url=f"{API_URL}/problem-set", params=params).json()    
    if len(data) == 0:
        return ProblemSet(id=None, name=name)    
    return ProblemSet(**data[0])

def getProblemByTitleAndProblemSet(title: str, problemSet: ProblemSet) -> Problem:
    params = {
        "title": title,
        "problemSetId": problemSet.id
    }
    problems = requests.get(url=f"{API_URL}/problem", params=params).json()
    if len(problems) == 0:
        return Problem(id=None, title=title, problemSet=problemSet)
    return Problem(id=problems[0]["id"], title=problems[0]["title"], problemSet=ProblemSet(**problems[0]["problemSet"]))    