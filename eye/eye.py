import py5

class Eye:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        # Give each eye a random starting frame offset so they blink independently
        self.frame_offset = py5.random(120)

    def display(self):
        py5.push_matrix()
        py5.translate(self.x, self.y)
        
        # Calculate blinking cycle with the individual offset
        ciclo = (py5.frame_count + self.frame_offset) % 120
        h = 100.0
        
        if 100 <= ciclo < 110:
            h = 100.0 - ((ciclo - 100) * 10.0)
        elif 110 <= ciclo <= 120:
            h = (ciclo - 110) * 10.0
                
        py5.no_stroke() 
        py5.fill(255)
        py5.ellipse(0, 0, 200, 100)
        
        py5.fill(50, 180, 220)
        py5.circle(0, 0, 90)
        
        py5.fill(20)
        py5.circle(0, 0, 40)
        
        py5.fill(255, 255, 255, 200)
        py5.circle(20, -15, 15)
        
        # Draw the eyelids as a mask over the white of the eye using a contour hole
        # Draw the eyelids as simple overlapping rectangles over the top and bottom
        # This is VASTLY more performant than generating 720 vertices per frame per eye!
        # The eye is 200 pixels wide and 100 pixels tall.
        # h represents the 'closed' amount logic:
        # h=100 -> fully open
        # h=0 -> fully closed
        
        py5.fill(250, 220, 200) # Background/skin color
        py5.no_stroke()
        
        # We need to cover the areas above and below the current 'opening' (h)
        cover_amount = (100.0 - h) / 2.0
        
        # To maintain the curved illusion of the eyelid, we can just draw 
        # flattened ellipses of the background color that encroach from top and bottom.
        
        # Top eyelid
        # Center is at (0, -50 - cover_amount)
        # Width needs to cover the eye (210), height is 100 + cover_amount*2
        py5.ellipse(0, -50 - cover_amount - 10, 220, 120 + cover_amount*2)
        
        # Bottom eyelid
        py5.ellipse(0, 50 + cover_amount + 10, 220, 120 + cover_amount*2)
        
        py5.pop_matrix()

# List to store all created eyes
eyes = []

def setup():
    py5.size(1200, 800)
    py5.background(250, 220, 200)

def draw():
    # Clear the background every frame to draw all eyes fresh
    py5.background(250, 220, 200)
    
    # Draw all the eyes that have been created
    for eye in eyes:
        eye.display()

def mouse_dragged():
    # Only limit how often eyes are created so they aren't completely on top of each other
    # by checking distance from the last created eye
    if len(eyes) > 0:
        last_eye = eyes[-1]
        dist = py5.dist(py5.mouse_x, py5.mouse_y, last_eye.x, last_eye.y)
        if dist > 50: # Only create a new eye if we moved at least 50 pixels
            eyes.append(Eye(py5.mouse_x, py5.mouse_y))
    else:
        eyes.append(Eye(py5.mouse_x, py5.mouse_y))

def mouse_pressed():
    # Create an eye immediately on click too
    eyes.append(Eye(py5.mouse_x, py5.mouse_y))

def key_pressed():
    # Press 'c' to clear the canvas
    global eyes
    if py5.key == 'c' or py5.key == 'C':
        eyes = []

# Inicia o programa e abre a janela
py5.run_sketch()