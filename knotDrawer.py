import drawsvg as dw

def save_SVG_Mosaic(mosaic):
    arc_stroke_width = 5
    arc_color = "black"
    border_stroke_width = 5
    border_color = "black"
    grid_stroke_width = 1
    grid_color = "black"

    # number of pixels padding the mosaic
    pad = 50

    # we assume the nested list is rectangular
    rows = len(mosaic)
    columns = len(mosaic[0])

    # setting the canvas size
    Canvas = dw.Drawing(100*columns+2*pad, 100*rows+2*pad, origin=(0,0))
    
    # making the inner grid of the mosaic
    # iterating through the columns to make the horizontal lines
    # then iterating through the rows to make the vertical lines
    for i in range(1,columns):
        Canvas.append(dw.Line(pad+100*i, pad, pad+100*i, 100*rows+pad, stroke=grid_color,stroke_width=grid_stroke_width))
    for j in range(1,rows):
        Canvas.append(dw.Line(pad, pad+100*j, 100*columns+pad, pad+100*j, stroke=grid_color, stroke_width=grid_stroke_width))

    # iterating through each entry of the nested list and drawing the tile
    path = dw.Path(stroke=arc_color,fill="none", stroke_width=arc_stroke_width)
    for i in range(columns):
        for j in range(rows):
            match mosaic[j][i]:
                case 1:
                    Canvas.append(path.M(pad+100*i, pad+100*j+50).A(50, 50, rot=0, large_arc=0, sweep=1, ex=pad+100*i+50, ey=pad+100*j+100))
                case 2:
                    Canvas.append(path.M(pad+100*i+50, pad+100*j+100).A(50, 50, rot=0, large_arc=0, sweep=1, ex=pad+100*i+100, ey=pad+100*j+50))
                case 3:
                    Canvas.append(path.M(pad+100*i+50, pad+100*j).A(50, 50, rot=0, large_arc=0, sweep=0, ex=pad+100*i+100, ey=pad+100*j+50))
                case 4: 
                    Canvas.append(path.M(pad+100*i, pad+100*j+50).A(50, 50, rot=0, large_arc=0, sweep=0, ex=pad+100*i+50, ey=pad+100*j))
                case 5:
                    Canvas.append(dw.Line(pad+100*i, pad+100*j+50, pad+100*i+100, pad+100*j+50, stroke=arc_color,stroke_width=arc_stroke_width))
                case 6:
                    Canvas.append(dw.Line(pad+100*i+50, pad+100*j, pad+100*i+50, pad+100*j+100, stroke=arc_color,stroke_width=arc_stroke_width))
                case 7: 
                    Canvas.append(path.M(pad+100*i, pad+100*j+50).A(50, 50, rot=0, large_arc=0, sweep=1, ex=pad+100*i+50, ey=pad+100*j+100))
                    Canvas.append(path.M(pad+100*i+50, pad+100*j).A(50, 50, rot=0, large_arc=0, sweep=0, ex=pad+100*i+100, ey=pad+100*j+50))
                case 8:
                    Canvas.append(path.M(pad+100*i, pad+100*j+50).A(50, 50, rot=0, large_arc=0, sweep=0, ex=pad+100*i+50, ey=pad+100*j))
                    Canvas.append(path.M(pad+100*i+50, pad+100*j+100).A(50, 50, rot=0, large_arc=0, sweep=1, ex=pad+100*i+100, ey=pad+100*j+50))
                case 9:
                    Canvas.append(dw.Line(pad+100*i, pad+100*j+50, pad+100*i+100, pad+100*j+50, stroke=arc_color,stroke_width=arc_stroke_width))
                    Canvas.append(dw.Line(pad+100*i+50, pad+100*j, pad+100*i+50, pad+100*j+40, stroke=arc_color,stroke_width=arc_stroke_width))
                    Canvas.append(dw.Line(pad+100*i+50, pad+100*j+60, pad+100*i+50, pad+100*j+100, stroke=arc_color,stroke_width=arc_stroke_width))
                case 10:
                    Canvas.append(dw.Line(pad+100*i+50, pad+100*j, pad+100*i+50, pad+100*j+100, stroke=arc_color,stroke_width=arc_stroke_width))
                    Canvas.append(dw.Line(pad+100*i, pad+100*j+50, pad+100*i+40, pad+100*j+50, stroke=arc_color,stroke_width=arc_stroke_width))
                    Canvas.append(dw.Line(pad+100*i+60, pad+100*j+50, pad+100*i+100, pad+100*j+50, stroke=arc_color,stroke_width=arc_stroke_width))

    # drawing border edges
    Canvas.append(dw.Rectangle(pad,pad,100*columns,100*rows,stroke=border_color,stroke_width=border_stroke_width, fill = "none"))

    Canvas.save_svg('mosaic.svg')

example = [[7,9,5],[8,10,6]]
save_SVG_Mosaic(example)
    

