class Circle:
    def __init__(self, centre, radius):
        self.centre = centre
        self.radius = radius

    def __contains__(self, item):
        squared_dist = (item[0] - self.centre[0])**2 + (item[1] - self.centre[1])**2
        return squared_dist <= self.radius**2
