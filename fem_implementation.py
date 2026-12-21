import numpy as np
from timeit import timeit

class RectLinElement():
    def __init__(self,
                 global_coords: list[int | float],
                 x_points: list[float],
                 y_points: list[float],
                 k_param: float,
                 h_squared: list[float] = None,):
        """
        Class for creating the rectangular linear element for Finite Element Method
        Parameters:
        - global_coords : List of global coordinates the element corresponds to
        - x_points: List containing boundary x values
        - y_points: List containing boundary y values
        - k_param: Value of the heat transfer parameter 'k' for material corresponding to the element
        - h_squared: List of squared lengths of element's sides, it is usefull to provide it if we
          know beforehand that many elements will have the same side lengths and repeating the same
          calculation is not necessary
        """

        # Assertions
        # --------------------------------------------------------------------------
        assert len(global_coords) == 4, f"Failed creating element: wrong amount  of global_coords given. There is {len(global_coords)}, should be 4!"
        # Transform global_coords items to integers in case they are floats
        self.global_coords = [int(coord) for coord in global_coords]
        
        assert len(x_points) == 2, f"Failed creating element: wrong amount of x_points given. There is {len(x_points)}, should be 2!"
        self.x_points = x_points

        assert len(y_points) == 2, f"Failed creating element: wrong amount of y_points given. There is {len(y_points)}, should be 2!"
        self.y_points = y_points

        # Check if h_squared (squared lengths of element's sides) is given. If it is, check for necessary conditions and skip manual calculation of lengths
        if h_squared is not None:
            assert len(h_squared) == 2, f"Failed creating element: wrong amount of side lengths [h] given. There is {len(h)}, should be 2!"
            self.hx2, self.hy2 = h_squared[0], h_squared[1]
        else:
            self.hx2, self.hy2 = (x_points[1] - x_points[0])**2, (y_points[1] - y_points[0])**2
        # --------------------------------------------------------------------------

        self.area = np.abs(x_points[1] - x_points[0]) * np.abs(y_points[1] - y_points[0])

        # Calculating four repeating components inside the local stiffness matrix
        _diag = 2*self.hx2 + 2*self.hy2
        _gaid = -2*self.hx2 + self.hy2
        _off1 = self.hx2 - 2*self.hy2
        _off2 = -self.hx2 - self.hy2

        # Calculating the stiffness matrix from components
        self.K = np.array([[_diag, _off1, _off2, _gaid],
                           [_off1, _diag, _gaid, _off2],
                           [_off2, _gaid, _diag, _off1],
                           [_gaid, _off2, _off1, _diag]])
        
        # Coefficient in front of the matrix and taking into account the heat transfer parameter 'k'
        self.K  = self.K * k_param / (6.0 * self.area)
        

def benchmark():
    obj = RectLinElement([1, 2, 3, 4], [0, 1], [0, 1], 5.0, (1.0, 1.0))

if __name__ == "__main__":
    obj = RectLinElement([1, 2, 3, 4], [0, 1], [0, 1], 5.0)
    print(obj.K)
    print(timeit(benchmark, number=1_000_000))

