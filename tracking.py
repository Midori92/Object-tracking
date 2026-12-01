from ultralytics import YOLO

class Track:
    def __init__(self,track_id, class_id, confidence,last_box):
        self.track_id = track_id
        self.class_id = class_id

        self.confidence = confidence
        self.last_box = last_box
        self.age = 1

        self.center = self.calculate_center(last_box)
        self.trajectory = [self.center]

    def calculate_center(self,box):
        x1,x2,y1,y2 = box

        cx = (x1+x2)/2
        cy =  (y1+y2)/2

        return (cx,cy)
    
    def update_tack(self,box, confidence):
        self.last_box = box
        self.confidence = confidence
        self.center = calculate_center(box)
        self.time_since_uptdate = 0
        self.trajectory.append(self.center)

    def step(self):
        self.age += 1
        self.time_since_uptdate += 1



model = YOLO("yolov8n.pt")

results = model(source=0, show=True, conf=0.4,classes=[0], save=True)

for result in results:
    names = [result.names[cls.item()] for cls in result.boxes.cls.int()]
    confs = result.boxes.conf
    print("Nom de la classe", names, "Confiance", confs)