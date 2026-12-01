

class Track:
    def __init__(self,track_id, class_id, confidence,last_box):
        self.track_id = track_id
        self.class_id = class_id

        self.confidence = confidence
        self.last_box = last_box
        self.time_since_update = 0
        self.age = 1

        self.center = self.calculate_center(last_box)
        self.trajectory = [self.center]

    def calculate_center(self,box):
        x1, y1, x2, y2 = box

        cx = (x1+x2)/2
        cy =  (y1+y2)/2

        return (cx,cy)
    
    def update_tack(self,last_box, confidence):
        self.last_box = last_box
        self.confidence = confidence
        self.center = self.calculate_center(last_box)
        self.time_since_uptdate = 0
        self.trajectory.append(self.center)

    def step(self):
        self.age += 1
        self.time_since_update += 1

# Création d'un premier objet
track = Track(
    track_id=1,
    last_box=[100, 50, 200, 250],
    class_id=0,
    confidence=0.92
)

print("ID :", track.track_id)
print("Centre :", track.center)
print("Trajectoire :", track.trajectory)

# Simulation d'une nouvelle frame
track.step()

track.update_tack(
    last_box = [120,60, 220, 260],
    confidence =0.95
)

print("\nAprès mise à jour :")
print("ID :", track.track_id)
print("Centre :", track.center)
print("Trajectoire :", track.trajectory)
print("Age :", track.age)
print("Temps depuis dernière détection :", track.time_since_update)