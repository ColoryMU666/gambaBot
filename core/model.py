class model():
    def __init__(self):
        self.points = {}
        self.bets = {}

    def __str__(self):
        res = "Points : \n"
        for k, v in self.points.items():
            res += f"{k} : {v}\n"
        res += "Bets : \n"
        for k, v in self.bets.items():
            res += f"{k} : {v}\n"
        return res
    
    def add_points(self, key, points):
        if key not in self.points.keys():
            self.points[key] = points
        else:
            self.points[key] = self.points[key] + points
    
    def place_bet(self, key, points):
        if self.points[key] < points:
            return False
        if key not in self.bets.keys():
            self.bets[key] = points
        else:
            self.bets[key] = self.bets[key] + points
        self.points[key] = self.points[key] - points
        return True

        
