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
        
        # Faz o olho pulsar de tamanho suavemente
        # O seno (sin) varia de -1 a 1. Ajustando para 0 a 1 e aplicando a escala (0.5x até 1.0x)
        pulse_amount = (py5.sin((py5.frame_count + self.frame_offset) * 0.05) + 1) / 2.0
        scale_factor = 0.5 + (0.5 * pulse_amount)
        py5.scale(scale_factor)
        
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
        # Outer shape limits the mask to the eye's physical boundary (202x102)
        # Inner contour creates the opening of the eye (200 x h)
        
        py5.fill(250, 220, 200) # Background/skin color
        py5.no_stroke()
        
        py5.begin_shape()
        # Outer boundary of the mask: just slightly larger than the eyeball (clockwise)
        for i in range(0, 361, 15): # Otimizado: pulos de 15 graus reduzem o custo de 360 para 24 vértices
            angle = py5.radians(i)
            py5.vertex(101 * py5.cos(angle), 51 * py5.sin(angle))
            
        py5.begin_contour()
        # Inner boundary of the mask: the opening of the eye (counter-clockwise)
        # h goes from 100 (open) to 0 (closed)
        h_opening = max(h, 0.1) # prevent exact 0 which could cause drawing glitches
        for i in range(360, -1, -15): # Otimizado: gera 24 vértices em vez de 360
            angle = py5.radians(i)
            py5.vertex(100 * py5.cos(angle), (h_opening / 2.0) * py5.sin(angle))
        py5.end_contour()
        py5.end_shape(py5.CLOSE)
        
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