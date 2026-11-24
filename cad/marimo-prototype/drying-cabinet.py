import marimo

__generated_with = "0.23.6"
app = marimo.App(width="columns")


@app.cell(column=0, hide_code=True)
def _():
    import marimo as mo
    import marimo_cad as cad
    import build123d as bd

    return bd, cad


@app.cell(hide_code=True)
def _():
    # ---- Ventilator (fan) ----
    fan_x = 80.0              # lengte fan, x-as [mm]
    fan_y = 80.0               # breedte fan, y-as [mm]
    fan_z = 25.0               # hoogte fan, z-as [mm]
    fan_corner_radius = 6.0    # hoekradius fan-behuizing, om de z-as [mm]

    fan_screw_inset = 4.5      # afstand schroefgat tot zijkant fan [mm]
    fan_screw_diameter = 4.3   # diameter schroefgat (verticaal, evenwijdig aan z-as) [mm]
    return fan_corner_radius, fan_screw_diameter, fan_screw_inset, fan_x, fan_y


@app.cell(hide_code=True)
def _():
    # ---- Algemeen ----
    wall_thickness = 2.4       # generieke wanddikte, PETG [mm]
    print_clearance = 0.4      # speling tussen in-elkaar-schuivende delen [mm]
    return print_clearance, wall_thickness


@app.cell(hide_code=True)
def _(wall_thickness):
    # ---- Kanaal fan -> samla bak ----
    fan_to_samla_distance = 60.0   # afstand fan-onderkant tot buitenkant samla bak [mm]
    fan_cap_lip_height = wall_thickness * 1.5
    return fan_cap_lip_height, fan_to_samla_distance


@app.cell(hide_code=True)
def _():
    # ---- Samla bak ----
    samla_hole_x = 90.0        # gat in samla-bodem, x-as [mm]
    samla_hole_y = 90.0        # gat in samla-bodem, y-as [mm]
    return samla_hole_x, samla_hole_y


@app.cell(hide_code=True)
def _():
    # ---- HEPA-filter ----
    filter_x = 150.0
    filter_y = 150.0
    filter_z = 20.0
    return


@app.cell(hide_code=True)
def _():
    # ---- Diffuser ----
    diffuser_x = 150.0
    diffuser_y = 150.0
    diffuser_z = 15.0
    diffuser_hole_x = 100.0    # uitstroomopening onder de diffuser, x-as
    diffuser_hole_y = 100.0    # uitstroomopening onder de diffuser, y-as
    return


@app.cell(hide_code=True)
def _():
    # ---- Elektronica-bakje ----
    electronics_x = 60.0
    electronics_y = 40.0
    electronics_z = 25.0
    wire_passthrough_diameter = 8.0   # draaddoorvoer
    return (
        electronics_x,
        electronics_y,
        electronics_z,
        wire_passthrough_diameter,
    )


@app.cell(hide_code=True)
def _(
    bd,
    fan_cap_lip_height,
    fan_corner_radius,
    fan_x,
    fan_y,
    print_clearance,
    wall_thickness,
):
    # Deel 1 — fan-deksel (stofkap)

    with bd.BuildPart() as fan_cap:
        with bd.BuildSketch() as _cap_top:
            bd.RectangleRounded(fan_x, fan_y, fan_corner_radius)
        bd.extrude(amount=wall_thickness)

        # lip aan de onderzijde die in de fanopening klikt, voor centrering
        _bottom_face = fan_cap.faces().sort_by(bd.Axis.Z)[0]
        with bd.BuildSketch(_bottom_face) as _cap_lip:
            bd.RectangleRounded(
                fan_x - 2 * wall_thickness - print_clearance,
                fan_y - 2 * wall_thickness - print_clearance,
                max(fan_corner_radius - wall_thickness, 1.0),
            )
        bd.extrude(amount=fan_cap_lip_height)
    return (fan_cap,)


@app.cell(hide_code=True)
def _(
    bd,
    fan_corner_radius,
    fan_screw_diameter,
    fan_screw_inset,
    fan_to_samla_distance,
    fan_x,
    fan_y,
    samla_hole_x,
    samla_hole_y,
    wall_thickness,
):
    # Deel 2
    # extra parameters
    flange_width = 12.0
    flange_thickness = wall_thickness * 1.5
    bolts_per_side = 3
    m3_clearance_diameter = 3.4
    fan_outlet_diameter = 70.0   # diameter van de ronde luchtopening van de fan
    hole_edge_margin = flange_width / 2   # afstand van boutgat tot de hoek van de flens

    def _edge_positions(length, count):
        usable = length - 2 * hole_edge_margin
        return [-usable / 2 + (i + 0.5) * usable / count for i in range(count)]
    
    with bd.BuildPart() as _fan_duct:
        # buitenkant
        with bd.BuildSketch() as _duct_fan_side:
            bd.RectangleRounded(fan_x, fan_y, fan_corner_radius)
        with bd.BuildSketch(bd.Plane.XY.offset(fan_to_samla_distance)) as _duct_samla_side:
            bd.Rectangle(samla_hole_x, samla_hole_y)
        bd.loft()

        # binnenkant wegsnijden
        with bd.BuildSketch() as _duct_fan_side_inner:
            bd.Circle(radius=fan_outlet_diameter / 2)
        with bd.BuildSketch(bd.Plane.XY.offset(fan_to_samla_distance)) as _duct_samla_side_inner:
            bd.Rectangle(
                samla_hole_x - 2 * wall_thickness,
                samla_hole_y - 2 * wall_thickness,
            )
        bd.loft(mode=bd.Mode.SUBTRACT)

        # montageschroefgaten fan-zijde
        _fan_side_face = _fan_duct.faces().sort_by(bd.Axis.Z)[0]
        with bd.Locations(_fan_side_face):
            with bd.GridLocations(
                fan_x - 2 * fan_screw_inset,
                fan_y - 2 * fan_screw_inset,
                2, 2,
            ):
                bd.Hole(radius=fan_screw_diameter / 2, depth=wall_thickness * 2)

        # flens samla-zijde
        _flange_plane = bd.Plane.XY.offset(fan_to_samla_distance)
        _flange_outer_x = samla_hole_x + 2 * flange_width
        _flange_outer_y = samla_hole_y + 2 * flange_width
        with bd.BuildSketch(_flange_plane) as _flange_sketch:
            bd.Rectangle(_flange_outer_x, _flange_outer_y)
            bd.Rectangle(
                samla_hole_x - 2 * wall_thickness,
                samla_hole_y - 2 * wall_thickness,
                mode=bd.Mode.SUBTRACT,
            )
        bd.extrude(amount=flange_thickness)

        # boutgaten in de flens
        _hole_plane = bd.Plane.XY.offset(fan_to_samla_distance + flange_thickness)
        _perp_x = samla_hole_x / 2 + flange_width / 2
        _perp_y = samla_hole_y / 2 + flange_width / 2
        _bolt_points = []
        for x in _edge_positions(samla_hole_x*1.3, bolts_per_side):
            _bolt_points += [(x, _perp_y), (x, -_perp_y)]
        for y in _edge_positions(samla_hole_y*1.3, bolts_per_side):
            _bolt_points += [(_perp_x, y), (-_perp_x, y)]

        with bd.Locations(_hole_plane):
            with bd.Locations(*_bolt_points):
                bd.Hole(radius=m3_clearance_diameter / 2, depth=flange_thickness * 2)

    fan_duct_final = bd.mirror(_fan_duct.part, about=bd.Plane.XY).move(
        bd.Location((0, 0, fan_to_samla_distance))
    )
    return fan_duct_final, flange_width


@app.cell(hide_code=True)
def _(bd, flange_width, samla_hole_x, samla_hole_y, wall_thickness):
    # Deel 3 — kanaal binnenkant samla bak, om filter en diffuser heen

    # vervangt de oude betekenis van filter_x / filter_y / filter_z
    # vervangt wall_thickness voor dit onderdeel
    filter_frame_wall_thickness = flange_width *1.5   # dik genoeg voor een M3 heat-insert
    filter_frame_x = 80.0 + filter_frame_wall_thickness * 2        # buitenmaat filterhouder, x-as
    filter_frame_y = 80.0 + filter_frame_wall_thickness * 2        # buitenmaat filterhouder, y-as
    filter_frame_depth = 20.0     # diepte van de houder (hoe diep het filterdoek zit)

    grille_bar_width = 3.0        # breedte van een rib in het hekwerk
    grille_opening = 12.0         # opening tussen de ribben
    grille_thickness = wall_thickness  # dikte van het hekwerk zelf


    heat_insert_diameter = 4.3     # buitendiameter heat-insert (M3), meestal 4.0-4.6mm
    heat_insert_depth = 5.5        # inbrandlengte van de insert
    inserts_per_side = 2           # aantal inserts per zijwand

    # vervangt de losse flange_outer_x/y en filter_frame_x/y
    duct_outer_x = samla_hole_x + 2 * flange_width
    duct_outer_y = samla_hole_y + 2 * flange_width

    flange_outer_x = duct_outer_x
    flange_outer_y = duct_outer_y
    filter_frame_x = duct_outer_x
    filter_frame_y = duct_outer_y

    def grille_line_count(length):
        cell_pitch = grille_bar_width + grille_opening
        return max(int((length - grille_bar_width) // cell_pitch), 1)

    with bd.BuildPart() as filter_holder:
        # zijwanden — ring, beide kanten nog volledig open
        with bd.BuildSketch() as fh_outer:
            bd.Rectangle(filter_frame_x, filter_frame_y)
        bd.extrude(amount=filter_frame_depth)

        with bd.BuildSketch() as fh_inner:
            bd.Rectangle(
                filter_frame_x - 2 * filter_frame_wall_thickness,
                filter_frame_y - 2 * filter_frame_wall_thickness,
            )
        bd.extrude(amount=filter_frame_depth, mode=bd.Mode.SUBTRACT)

        # hekwerk aan de onderkant, tegen doorzakken van het filterdoek
        cell_pitch = grille_bar_width + grille_opening
        n_x = grille_line_count(filter_frame_x - 2 * filter_frame_wall_thickness)
        n_y = grille_line_count(filter_frame_y - 2 * filter_frame_wall_thickness)

        bottom_face = filter_holder.faces().sort_by(bd.Axis.Z)[0]
        with bd.BuildSketch(bottom_face) as fh_grille:
            bd.Rectangle(filter_frame_x, filter_frame_y)
            with bd.GridLocations(cell_pitch, cell_pitch, n_x, n_y):
                bd.Rectangle(grille_opening, grille_opening, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=grille_thickness)

        # heat-insert gaten, horizontaal de zijwanden in, halverwege de diepte
        insert_z = filter_frame_depth / 2
        side_faces = filter_holder.faces().filter_by(bd.Axis.Z, reverse=True)
        # side_faces bevat nu de 4 verticale wanden (normaal loodrecht op Z)

        for face in side_faces:
            with bd.Locations(face):
                with bd.GridLocations(
                    x_spacing=1,  # wordt hieronder overschreven per rij, zie toelichting
                    y_spacing=1,
                    x_count=1,
                    y_count=1,
                ):
                    pass  # placeholder, zie herziene aanpak hieronder
    return (filter_holder,)


@app.cell(hide_code=True)
def _(
    bd,
    electronics_x,
    electronics_y,
    electronics_z,
    wall_thickness,
    wire_passthrough_diameter,
):
    # Deel 4 — elektronicabakje

    with bd.BuildPart() as electronics_box:
        with bd.BuildSketch() as _eb_sketch:
            bd.Rectangle(electronics_x, electronics_y)
        bd.extrude(amount=electronics_z)

        _top_face = electronics_box.faces().sort_by(bd.Axis.Z)[-1]
        bd.offset(amount=-wall_thickness, openings=_top_face)

        # draaddoorvoer in een zijwand
        _side_face = electronics_box.faces().sort_by(bd.Axis.Y)[0]
        with bd.Locations(_side_face):
            bd.Hole(radius=wire_passthrough_diameter / 2, depth=wall_thickness * 2)
    return


@app.cell(hide_code=True)
def _(bd, electronics_x, electronics_y, print_clearance, wall_thickness):
    # Deel 5 — deksel elektronicabakje
    with bd.BuildPart() as electronics_lid:
        with bd.BuildSketch() as _lid_top:
            bd.Rectangle(electronics_x, electronics_y)
        bd.extrude(amount=wall_thickness)

        _bottom_face = electronics_lid.faces().sort_by(bd.Axis.Z)[0]
        with bd.BuildSketch(_bottom_face) as _lid_lip:
            bd.Rectangle(
                electronics_x - 2 * wall_thickness - print_clearance,
                electronics_y - 2 * wall_thickness - print_clearance,
            )
        bd.extrude(amount=wall_thickness * 1.5)
    return


@app.cell(column=1, hide_code=True)
def _(cad, fan_cap, fan_duct_final, filter_holder):
    viewer = cad.Viewer()
    viewer.render({
        "fan_cap": fan_cap, 
        "fan_duct": fan_duct_final,
        "filter_holder": filter_holder,
        # "electronics_box", electronics_box,
        # "electronics_lid": electronics_lid,
    })
    viewer
    return


if __name__ == "__main__":
    app.run()
