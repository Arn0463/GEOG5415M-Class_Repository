# points.py
# A simple py file that contains a list of points and a function that reads
# the list and returns the points

# ****************** EDIT BELOW ******************
# Add your point as a new item in the list. 
# Create a new line for your point, and don't forget the square brackets and the comma
# Points should be in the following format:
# [ latitude, longitude, "description" ],

points_list = [
    [  53.808478, -1.5527924, "University of Leeds" ],
    [  53.840032, -1.6432286, "Nick's neighbourhood" ],

    # Add more points here

     [ 53.792125572338215, -1.539759638196141, "The Tetley" ],
     [ 53.80010498914858, -1.5406602241317697, "The Grand Theatre & Opera House" ],
]

def get_points():
    """Return the list of points"""
    return points_list
