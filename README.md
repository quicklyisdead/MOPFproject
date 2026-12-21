# Modelling of Physical Fields Project

### Program functionalities:

- [ ] Implementation of the Galerkin Finite Element Method
- [ ] Use of 2D finite elements (e.g., triangular elements)
- [ ] First-order (linear) elements — nodes located at the element vertices
- [ ] Modelling of a physical field (e.g., temperature distribution)
- [ ] Two-dimensional problem formulation, with the possibility to run calculations for cases that cannot be reduced to 1D
- [ ] Fixed material parameters — for each material, parameters are constant, but different materials can have different values; the program must support domains with multiple materials having different
- [ ] material properties
- [ ] Mesh refinement functionality — user must be able to increase the number of elements
- [ ] Implementation of both Dirichlet and Neumann boundary conditions
- [ ] Input file including all necessary parameters for the computation, including the definition of the computational domain and the number of subdomains. The user must be able to specify the number of subdomains. (For all dimensional parameters, include units.)
- [ ] Output file containing computed results (Include symbols for physical quantities and units in the
- [ ] header rows. Results must be organized in columns.)
- [ ] Functionality to generate X–Y plots showing the solution along a specified line in the 2D domain, obtained using nodal values and interpolation based on shape functions
- [ ] Verified correct functionality and stability of the program (e.g., consistent results, no runtime errors)

### Additional functionalities

- [ ] Option to perform calculations using first-order or second-order elements, with the possibility to choose the element order for a given calculation
- [ ] Option to generate 2D domain maps showing the solution, obtained using nodal values and interpolation based on shape functions (+0.5 for linear elements only, +1.0 for both linear and nonlinear elements)