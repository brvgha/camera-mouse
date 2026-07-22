from collections import deque
import numpy as np


class MovingAverage:

    def __init__(self, window_size=5):

        self.points = deque(
            maxlen=window_size
        )


    def smooth(self, point):

        self.points.append(point)

        points = np.array(
            self.points
        )

        return points.mean(axis=0)