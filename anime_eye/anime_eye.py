import py5

def setup():
    py5.size(600, 600)
    py5.no_loop()
    py5.smooth()

def draw():
    py5.background(255, 240, 230)  # Skin tone
    
    cx, cy = py5.width / 2, py5.height / 2
    
    # Eyebrow
    py5.no_fill()
    py5.stroke(80, 40, 40)
    py5.stroke_weight(12)
    py5.stroke_cap(py5.ROUND)
    py5.arc(cx, cy - 120, 250, 80, py5.PI + py5.QUARTER_PI, py5.TWO_PI - py5.QUARTER_PI)
    
    # Eyelid crease
    py5.stroke_weight(4)
    py5.stroke(180, 130, 120)
    py5.arc(cx, cy - 50, 200, 60, py5.PI + 0.3, py5.TWO_PI - 0.3)
    
    # Sclera (White of the eye)
    py5.fill(255)
    py5.no_stroke()
    py5.begin_shape()
    py5.vertex(cx - 120, cy)
    py5.bezier_vertex(cx - 50, cy - 80, cx + 50, cy - 80, cx + 120, cy + 10)
    py5.bezier_vertex(cx + 50, cy + 40, cx - 50, cy + 40, cx - 120, cy)
    py5.end_shape(py5.CLOSE)
    
    # Top sclera shadow
    py5.fill(220, 220, 230)
    py5.begin_shape()
    py5.vertex(cx - 120, cy)
    py5.bezier_vertex(cx - 50, cy - 80, cx + 50, cy - 80, cx + 120, cy + 10)
    py5.bezier_vertex(cx + 50, cy - 20, cx - 50, cy - 20, cx - 120, cy)
    py5.end_shape(py5.CLOSE)
    
    # Iris base (Gradient from dark blue to light blue/cyan)
    py5.push_matrix()
    py5.translate(cx, cy - 10)
    py5.no_stroke()
    
    for r in range(160, 40, -4):
        inter = (r - 40) / 120.0
        c1 = py5.color(0, 180, 255)
        c2 = py5.color(10, 15, 60)
        py5.fill(py5.lerp_color(c1, c2, inter))
        py5.ellipse(0, 0, r * 0.85, r)
        
    # Pupil
    py5.fill(10, 15, 30)
    py5.ellipse(0, 15, 50, 70)
    
    # Lower iris reflection
    py5.fill(100, 230, 255, 180)
    py5.arc(0, 0, 110, 120, py5.QUARTER_PI, py5.PI - py5.QUARTER_PI)
    py5.fill(255, 240, 230)
    py5.arc(0, 0, 90, 100, py5.QUARTER_PI, py5.PI - py5.QUARTER_PI)

    # Iris details (highlights/sparkles)
    py5.fill(255)
    # Primary highlight
    py5.ellipse(-30, -35, 45, 55)
    # Secondary highlight
    py5.ellipse(40, 25, 20, 25)
    # Tiny dot
    py5.ellipse(-15, 35, 10, 10)
    
    py5.pop_matrix()
    
    # Upper eyelash
    py5.no_fill()
    py5.stroke(25, 15, 15)
    py5.stroke_weight(18)
    py5.stroke_cap(py5.ROUND)
    py5.begin_shape()
    py5.vertex(cx - 140, cy + 15)
    py5.bezier_vertex(cx - 80, cy - 90, cx + 80, cy - 90, cx + 140, cy + 25)
    py5.end_shape()
    
    # Eyelash spikes (upper wing)
    py5.fill(25, 15, 15)
    py5.no_stroke()
    py5.begin_shape()
    py5.vertex(cx + 120, cy - 5)
    py5.vertex(cx + 170, cy - 25)
    py5.vertex(cx + 100, cy - 30)
    py5.end_shape(py5.CLOSE)
    
    py5.begin_shape()
    py5.vertex(cx + 90, cy - 35)
    py5.vertex(cx + 130, cy - 60)
    py5.vertex(cx + 70, cy - 45)
    py5.end_shape(py5.CLOSE)
    
    # Lower eyelash
    py5.no_fill()
    py5.stroke(25, 15, 15)
    py5.stroke_weight(5)
    py5.begin_shape()
    py5.vertex(cx - 110, cy + 20)
    py5.bezier_vertex(cx - 50, cy + 50, cx + 50, cy + 50, cx + 90, cy + 30)
    py5.end_shape()
    
    # Small lower lashes
    py5.stroke_weight(4)
    py5.line(cx - 80, cy + 32, cx - 90, cy + 45)
    py5.line(cx - 30, cy + 40, cx - 35, cy + 55)
    py5.line(cx + 25, cy + 39, cx + 35, cy + 53)
    py5.line(cx + 70, cy + 31, cx + 85, cy + 42)

py5.run_sketch()
