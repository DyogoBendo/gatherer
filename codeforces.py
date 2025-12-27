import requests
from datetime import datetime
from domain import Problem, ContestParticipation, ProblemAttempt
from api_services import getProblemSetByName, getProblemByTitleAndProblemSet, getContestByTitle

class Codeforces:
    url: str    
    contest_id: str
    CODEFORCES_API_CONTEST_URL = "https://codeforces.com/api/contest.standings"        
    handle: str
    
    def __init__(self, url: str, handle: str):
        self.url = url        
        self.contest_id = self.extract_id() 
        self.handle = handle   
    
    def extract_id(self) -> str:
        return self.url.split("/")[4]        
    
    def get_entry(self, data) -> ContestParticipation:
        contest_data = data["contest"]
        contest_name = contest_data["name"]        
        contest = getContestByTitle(title=contest_name)
        
        problems = data["problems"]
        contest_participation = data["rows"][0]
        rank = contest_participation["rank"]
        points = contest_participation["points"]            
        party = contest_participation["party"]        
        start_time = party.get("startTimeSeconds", 0)        
        problem_results = contest_participation["problemResults"]        
        date = datetime.fromtimestamp(start_time).strftime("%d-%m-%Y")          
        
        problemSet = getProblemSetByName(contest_name)
    
        all_problems = []        
        for i in range(len(problems)):
            problem_info = problems[i]
            problem_result = problem_results[i]
            
            name = problem_info["name"]
            index = problem_info["index"]
            
            problem = getProblemByTitleAndProblemSet(title=name, problemSet=problemSet)
            
            wa = None
            time = None
            points = int(problem_result["points"])                
            solved = False
                                   
            if points > 0:                    
                wa = problem_result["rejectedAttemptCount"]
                time = int(problem_result["bestSubmissionTimeSeconds"]/60)                                
                solved = True                    
                
            problemAttempt = ProblemAttempt(problem=problem, problemIndex=index, solved=solved, wa=wa, time=time)
                            
            all_problems.append(problemAttempt)                   
                
        return ContestParticipation(contest=contest, problemAttempts=all_problems)
    
    def get_data(self) -> ContestParticipation:
        params = {
            "contestId": self.contest_id,
            "from": 1,
            "count": 1,
            "showUnofficial": True,
            "handles": self.handle,
            "participantTypes": "CONTESTANT,VIRTUAL"
        }                                
        response = requests.get(url=self.CODEFORCES_API_CONTEST_URL, params=params)    
        data = response.json()["result"]                                
        return self.get_entry(data)
        