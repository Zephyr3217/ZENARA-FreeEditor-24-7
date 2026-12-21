"""FreeEditor Mode C. Run through mode-c.mjs with Blender's bundled Python."""
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

# World coordinates use Z up. The camera looks toward +Y.
scene = bpy.context.scene
radians = math.radians


def rgb(value):
    return tuple((int(value[i:i+2], 16) / 255.0) ** 2.2 for i in (0, 2, 4)) + (1,)


def paint(name, base, shade=None):
    """A soft band of shadow between two flat ink colors."""
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = rgb(base)
    if bpy.app.version < (5, 0, 0):
        mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()

    def node(kind, x):
        n = nodes.new('ShaderNode' + kind)
        n.location = (x, 0)
        return n

    surface = node('Emission', 120)
    surface.inputs[0].default_value = rgb(base)
    if shade:
        diffuse = node('BsdfDiffuse', -640)
        value = node('ShaderToRGB', -470)
        band = node('ValToRGB', -260)
        low, high = band.color_ramp.elements
        low.position, low.color = .18, rgb(shade)
        high.position, high.color = .5, rgb(base)
        band.color_ramp.interpolation = 'EASE'
        links.new(diffuse.outputs[0], value.inputs[0])
        links.new(value.outputs[0], band.inputs[0])
        links.new(band.outputs[0], surface.inputs[0])
    links.new(surface.outputs[0], node('OutputMaterial', 320).inputs[0])
    return mat


def setup(obj, name, parent, pos, scale=(1, 1, 1), tilt=(0, 0, 0)):
    obj.name = name
    obj.parent = parent
    obj.location = pos
    obj.scale = scale
    obj.rotation_euler = tuple(map(radians, tilt))
    return obj


def handle(name, parent=None, pos=(0, 0, 0)):
    obj = bpy.data.objects.new(name, None)
    scene.collection.objects.link(obj)
    obj.empty_display_size = .18
    return setup(obj, name, parent, pos)


def oval(name, parent, pos, size, mat, tilt=(0, 0, 0), edge=0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20)
    obj = setup(bpy.context.object, name, parent, pos, size, tilt)
    obj.data.materials.append(mat)
    for face in obj.data.polygons:
        face.use_smooth = True
    if edge:
        # A reversed shell draws a silhouette from any camera angle.
        shell = bpy.data.objects.new(name + ' • ink', obj.data.copy())
        scene.collection.objects.link(shell)
        shell.data.materials[0] = ink
        shell.data.flip_normals()
        shell.parent = obj
        shell.scale = tuple(1 + edge / s for s in size)
        shell.hide_select = True
    return obj


def mark(name, parent, points, radius, mat):
    curve = bpy.data.curves.new(name, 'CURVE')
    curve.dimensions = '3D'
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    spline = curve.splines.new('BEZIER')
    spline.bezier_points.add(len(points) - 1)
    for pt, xyz in zip(spline.bezier_points, points):
        pt.co = xyz
        pt.handle_left_type = pt.handle_right_type = 'AUTO'
    curve.materials.append(mat)
    obj = bpy.data.objects.new(name, curve)
    scene.collection.objects.link(obj)
    obj.parent = parent
    return obj


def animate(obj, field, keys):
    for frame, value in keys:
        if field == 'rotation_euler':
            value = tuple(map(radians, value))
        setattr(obj, field, value)
        obj.keyframe_insert(data_path=field, frame=frame)


def garden():
    meadow = paint('Meadow', 'A8D884')
    hill = paint('Hill', '83CBAD', '63B6A1')
    hedge = paint('Hedge', '61B998', '459B88')
    cloud = paint('Cloud', 'FFFDFA', 'E3F3FD')
    petals = paint('Daisy', 'FFFEFA', 'EBE5EF')
    gold = paint('Pollen', 'FFAF41')
    grass = paint('Grass', '73BA6F')
    grass_tip = paint('Lime', 'D7EC91')
    garden = handle('Meadow')
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0))
    floor = bpy.context.object
    floor.name = 'Lawn'
    floor.data.materials.append(meadow)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 21, 9), rotation=(math.pi/2, 0, 0))
    sky = bpy.context.object
    sky.name = 'Sky backdrop'
    sky.data.materials.append(paint('Sky blue', '91D9FF'))
    for x, radius, height in [(-9, 6, 4), (-3, 4.1, 2.6), (3.3, 4.9, 3), (11, 5.4, 4.6)]:
        oval('Far hill', garden, (x, 11, -.5), (radius, 3, height), hill)
    for x, y, z, scale in [(-3.9, 6.4, 2.98, .73), (4.1, 8, 3.36, .79),
                            (-2.3, 7, 5.25, .55)]:
        for dx, dz, r in [(-.8, .05, .55), (0, .26, .75), (.87, .07, .53)]:
            oval('Cloud puff', garden, (x+dx*scale, y, z+dz*scale),
                 (1.2*r*scale, r*scale, r*scale), cloud)
    for side in (-1, 1):
        for i, height in enumerate((.52, .88, .65, 1.09, .78, .5)):
            oval('Hedge', garden, (side*(1.8+i*.76), 4.5, .1), (.79, .8, height), hedge)
    for i, (x, y, height) in enumerate([(-2.25, .65, .63), (-1.87, .44, .43),
                                         (2.2, .47, .71), (2.62, 1, .47), (1.24, .76, .28)]):
        plant = handle('Daisy', garden, (x, y, 0))
        mark('Stem', plant, [(0, 0, 0), (.03, 0, height*.5), (0, 0, height)], .021, hedge)
        for j in range(6):
            a = j*math.pi/3
            oval('Petal', plant, (.115*math.sin(a), 0, height+.115*math.cos(a)),
                 (.073, .055, .115), petals, (0, j*60, 0))
        oval('Center', plant, (0, -.056, height), (.086, .06, .086), gold)
        plant.scale = (height*1.45,)*3
        animate(plant, 'rotation_euler', [(f, (0, 8*math.sin(i+f/10), 0)) for f in (1, 18, 36, 54, 72)])
    for x, y in [(-2.9, -.95), (2.1, -.65), (3.5, 0), (-1.5, 1.15),
                 (-1.16, -.5), (1.45, .35), (-.8, 2.4), (1.1, 3.25)]:
        for d in (-1, 0, 1):
            oval('Blade', garden, (x + d*.09, y, .08), (.05, .04, .16 if not d else .12),
                 grass if d else grass_tip, (0, 30*d, 0))


def chick(color):
    colors = {'mango': ('FFBF43', 'EC7831'), 'berry': ('C99BF9', '9960CF'),
              'mint': ('60DEC4', '239C95')}
    fluff = paint('Pip • plumage', *colors[color])
    cream = paint('Pip • bib', 'FFF1C8', 'FFC37A')
    orange = paint('Pip • beak and feet', 'FF9240', 'DB493E')
    cheek = paint('Pip • blush', 'FF9180')
    red = paint('Pip • crest', 'FF6254', 'C03858')
    eyes = paint('Pip • eyes', 'FFFEFA', 'EEE3EF')
    white = paint('Eye glints', 'FFFFFF')
    shade = paint('Contact shadow', '82BA75')
    shadow = oval('Shadow', None, (0, 0, .012), (.96, .53, .011), shade)
    shadow.location.x = .85
    rig = handle('Pip • hop')
    torso = handle('Pip • bounce', rig, (0, 0, .17))
    oval('Body', torso, (0, .04, .74), (.765, .65, .76), fluff, edge=.019)
    oval('Bib', torso, (0, -.383, .67), (.58, .29, .56), cream)
    head = handle('Pip • look', torso, (0, -.085, 1.54))
    oval('Head', head, (0, 0, 0), (1.02, .865, .883), fluff, edge=.019)
    for i in (-1, 0, 1):
        oval('Crest', head, (i*.147, .03, .884 if i else .927),
             (.104, .104, .201 if i else .22), red, (0, 25*i, 0), .012)
    oval('Upper beak', head, (0, -.865, -.102), (.213, .181, .092), orange, edge=.012)
    lower = oval('Lower beak', head, (0, -.875, -.20), (.162, .125, .064), orange, edge=.011)
    animate(lower, 'location', [(f, (0, -.875, h)) for f, h in
                                [(1, -.20), (17, -.20), (22, -.26), (28, -.21), (51, -.21),
                                 (56, -.255), (60, -.20), (65, -.245), (72, -.24)]])
    for side, label in [(-1, 'L'), (1, 'R')]:
        x = side*.425
        oval('Blush ' + label, head, (side*.646, -.616, -.166),
             (.138, .038, .07), cheek, (0, 0, 40*side))
        eye = handle('Blink ' + label, head, (x, -.725, .108))
        oval('Eye ' + label, eye, (0, 0, 0), (.277, .176, .312), eyes, edge=.012)
        iris = handle('Gaze ' + label, eye)
        oval('Pupil ' + label, iris, (0, 0, 0), (.118, .066, .154), ink)
        oval('Glint ' + label, iris, (-.029, -.055, .062), (.04, .018, .04), white)
        animate(iris, 'location', [(f, (dx-.027*side, -.155, z)) for f, dx, z in
                 [(1, 0, -.042), (8, 0, -.04), (13, -.072, .075), (27, -.034, .098),
                  (35, .07, .06), (46, .07, .074), (54, 0, .093), (67, 0, .098), (72, 0, .045)]])
        animate(eye, 'scale', [(f, (1, 1, z)) for f, z in
                 [(1, 1), (6, 1), (8, .045), (10, 1), (39, 1), (41, .07), (43, 1), (72, 1)]])
        brow = mark('Brow ' + label, head, [(-.139, 0, 0), (0, -.02, .042), (.139, .01, .007)], .023, ink)
        animate(brow, 'location', [(f, (x, -.613, h)) for f, h in
                                     [(1, .467), (12, .47), (18, .58), (31, .52),
                                      (46, .48), (53, .57), (72, .55)]])
        wing = handle('Flap ' + label, torso, (side*.64, -.04, .94))
        oval('Wing ' + label, wing, (side*.089, 0, -.22), (.21, .302, .38), fluff, edge=.014)
        animate(wing, 'rotation_euler', [(f, (0, -side*a, 0)) for f, a in
                 [(1, 6), (15, 5), (21, 36), (31, 7), (40, 2), (44, 104),
                  (47, 40), (50, 83), (53, 8), (60, 14), (72, 5)]])
        oval('Foot ' + label, rig, (side*.322, -.08, .118),
             (.215, .345, .108), orange, (0, 0, side*14), .011)
    animate(head, 'rotation_euler', [(f, angles) for f, angles in [
        (1, (6, 8, 8)), (9, (6, 8, 8)), (17, (-9, -13, -28)), (23, (-8, -10, -25)),
        (35, (-4, 13, 26)), (41, (1, 9, 31)), (47, (-16, -8, 15)), (54, (6, 4, 6)),
        (60, (-8, 0, 0)), (68, (-6, 0, 0)), (72, (-4, 0, 0))]])
    # Anticipation, 12 frames of ballistic travel, then settle with planted feet.
    animate(torso, 'scale', [(f, (s**-.5, s**-.5, s)) for f, s in [
        (1, 1), (11, .98), (19, 1.045), (29, 1), (36, 1), (40, .84), (42, 1.08),
        (48, 1), (53, 1.035), (55, .85), (59, 1.025), (64, 1), (72, 1)]])
    animate(rig, 'location', [(42+i, (.85, 0, .47*(1-((i-6)/6)**2))) for i in range(13)])
    animate(shadow, 'scale', [(f, (w, w*.54, .011)) for f, w in [(42, .96), (48, .67), (54, .96)]])


def buddy():
    """Ink strokes have real depth. Local pivots keep the joints connected."""
    paper = paint('Scout • porcelain', 'FFFEF3', 'CFCEE1')
    purple = paint('Scout • violet', '9863FD', '6840C9')
    rose = paint('Scout • cheeks', 'FFB2A0')
    dark = paint('Scout • expression', '261E37')
    tongue = paint('Scout • tongue', 'FC7785')
    root = handle('Scout • stickman', pos=(-1.31, -.34, 0))
    oval('Scout shadow', root, (0, 0, .016), (.68, .34, .011), paint('Grass shadow', '82BA75'))
    for sign in (-1, 1):
        mark('Leg', root, [(0, 0, .92), (.18*sign, -.048, .55), (.31*sign, 0, .16)], .061, dark)
        oval('Shoe', root, (.34*sign, -.036, .122), (.185, .22, .117), dark, (0, 0, 22*sign))
        oval('Shoe tip', root, (.37*sign, -.162, .114), (.13, .098, .069), paper)
    spine = handle('Scout • lean', root, (0, 0, .9))
    mark('Spine', spine, [(0, 0, -.05), (-.05, .01, .36), (0, 0, .93)], .072, dark)
    head = handle('Scout • look', spine, (0, 0, 1.38))
    oval('Scout head', head, (0, 0, 0), (.56, .526, .566), paper, edge=.025)
    mark('Curl', head, [(-.07, 0, .53), (-.16, -.01, .723), (-.3, -.035, .714)], .026, dark)
    mark('Curl', head, [(-.08, 0, .53), (-.011, .012, .68), (.08, .013, .699)], .025, dark)
    for sign in (-1, 1):
        eye = handle('Scout • blink', head, (sign*.191, -.498, .028))
        oval('Scout eye', eye, (0, 0, 0), (.056, .04, .101), dark)
        oval('Catchlight', eye, (.013, -.033, .04), (.015, .009, .019), paper)
        animate(eye, 'scale', [(f, (1, 1, v)) for f, v in [
            (1, 1), (14, 1), (16, .07), (18, 1), (41, 1), (46, 1.28),
            (56, 1), (61, .05), (65, 1), (72, 1)]])
        mark('Eyebrow', head, [(sign*.127, -.47, .191), (sign*.17, -.455, .226),
                               (sign*.253, -.424, .216)], .019, dark)
        oval('Cheek', head, (sign*.302, -.432, -.099), (.077, .023, .036), rose, (0, 0, 29*sign))
    smile = handle('Scout • laugh', head, (.01, -.503, -.16))
    oval('Smile', smile, (0, 0, 0), (.114, .038, .106), dark)
    oval('Tongue', smile, (0, -.033, -.043), (.073, .011, .045), tongue)
    animate(smile, 'scale', [(f, (x, 1, z)) for f, x, z in [
        (1, 1, .38), (19, .85, .52), (31, .8, .49), (46, .56, 1.15),
        (54, .65, .96), (60, 1.14, .86), (65, 1.18, .65), (70, 1.12, 1)]])
    animate(head, 'rotation_euler', [(f, a) for f, a in [
        (1, (15, -10, 34)), (12, (8, -7, 32)), (23, (-6, 6, 30)),
        (32, (-14, 4, 44)), (44, (-9, -5, 52)), (55, (-15, -5, 41)),
        (63, (-6, 6, 27)), (72, (0, 4, 18))]])
    animate(spine, 'rotation_euler', [(1, (0, 0, 0)), (9, (0, 0, 0)), (20, (0, 6, 0)),
                                       (40, (0, 4, 0)), (47, (0, -9, 0)),
                                       (56, (0, -7, 0)), (64, (0, 7, 0)), (72, (0, 3, 0))])
    arm = handle('Scout • release', spine, (0, -.023, .622))
    mark('Forearm', arm, [(0, 0, 0), (.374, -.05, .026), (.68, -.136, .241)], .053, dark)
    oval('Palm', arm, (.722, -.14, .26), (.131, .093, .083), paper, (0, -13, 0), .016)
    oval('Thumb', arm, (.642, -.199, .312), (.058, .054, .061), paper, edge=.011)
    animate(arm, 'rotation_euler', [(f, (0, t, 0)) for f, t in [
        (1, 0), (8, 0), (15, -17), (21, -14), (29, 36), (38, 59), (45, 74),
        (55, 65), (64, 20), (72, 28)]])
    other = handle('Scout • wave', spine, (0, .012, .624))
    mark('Left forearm', other, [(0, 0, 0), (-.32, -.049, -.123), (-.478, -.12, -.51)], .053, dark)
    oval('Glove', other, (-.49, -.116, -.55), (.105, .106, .127), paper, edge=.016)
    animate(other, 'rotation_euler', [(f, (0, t, 0)) for f, t in [
        (1, 4), (32, -5), (40, 5), (46, 76), (52, 57), (59, 69), (72, 4)]])
    oval('Neckerchief', spine, (0, -.042, .757), (.206, .181, .092), purple, edge=.016)
    scarf = handle('Scout • scarf', spine, (-.12, .047, .735))
    for d in [0, 1]:
        oval('Scarf tail', scarf, (-.198, d*.049, -.096-.115*d),
             (.27, .044, .079), purple, (0, -19-31*d, 0), .014)
    animate(scarf, 'rotation_euler', [(f, (0, t, 0)) for f, t in [
        (1, 0), (15, 9), (28, -8), (43, 5), (49, 28), (57, -12), (64, 7), (72, 0)]])

def visitor():
    light = paint('Glow', 'FFF672', 'FFBA32')
    blue = paint('Gossamer', 'DEF9FF', 'A1CBF5')
    perch = handle('Firefly • origin', pos=(.85, 0, 0))
    bug = handle('Firefly • flight', perch)
    oval('Firefly', bug, (0, 0, 0), (.161, .145, .164), light, edge=.014)
    for side in (-1, 1):
        oval('Firefly eye', bug, (side*.054, -.139, .03), (.018, .014, .036), ink)
        wing = handle('Flutter', bug, (side*.069, .038, .11))
        oval('Firefly wing', wing, (0, 0, .109), (.072, .03, .132), blue, edge=.009)
        animate(wing, 'rotation_euler', [(f, (0, side*(35 if f%4==1 else 82), 0))
                                        for f in range(1, 74, 2)])
    animate(bug, 'location', [
        (1, (-1.43, -.50, 2.035)), (7, (-1.43, -.50, 2.035)), (10, (-1.5, -.53, 2.23)), (16, (-1.36, -.43, 2.39)),
        (22, (-1.42, -.29, 2.54)), (29, (-.15, -.48, 3.13)), (35, (1.45, -.28, 2.43)),
        (41, (1.46, -.19, 2.34)), (49, (1.32, -.32, 3.29)), (55, (.38, -.38, 3.18)),
        (61, (0, -.27, 3.037)), (68, (0, -.23, 3.001)), (72, (0, -.204, 3.01))])
    animate(bug, 'rotation_euler', [(1, (0, 0, 45)), (30, (0, 8, 50)),
                                    (38, (0, -7, -47)), (60, (0, 0, 0))])


def robot(color):
    """An original little wind-up explorer. No downloaded mesh or textures."""
    palette = {'mint': ('55DECE', '158D9C'), 'mango': ('FFBA49', 'E76239'),
               'berry': ('B696FF', '7C5BD4')}
    enamel = paint('Enamel', *palette[color])
    ivory = paint('Porcelain', 'FFFCEB', 'CBD7EF')
    night = paint('Face panel', '27334D', '172135')
    turquoise = paint('Pixels', '91FFEC')
    coral = paint('Light', 'FF724A', 'D33964')
    brass = paint('Brass', 'FFD771', 'ED9748')
    base = handle('Robot • feet')
    body = handle('Robot • torso', base, (0, 0, .9))
    oval('Jacket', body, (0, 0, -.01), (.54, .4, .54), enamel, edge=.022)
    oval('Belt', body, (0, 0, -.245), (.49, .374, .218), ivory, edge=.018)
    oval('Badge', body, (0, -.389, .022), (.165, .047, .165), night, edge=.012)
    oval('Power', body, (0, -.435, .022), (.087, .02, .087), brass)
    oval('Neck', body, (0, 0, .47), (.27, .27, .204), night, edge=.014)
    head = handle('Robot • look', body, (0, 0, 1.112))
    oval('Helmet', head, (0, 0, 0), (.984, .68, .699), enamel, edge=.024)
    oval('Rim', head, (0, -.35, -.052), (.882, .455, .56), ivory, edge=.014)
    oval('Visor', head, (0, -.402, -.062), (.823, .49, .493), night)
    mark('Antenna', head, [(0, 0, .66), (.036, 0, .819), (.14, 0, .967)], .038, night)
    oval('Beacon', head, (.14, 0, .99), (.148, .148, .148), coral, edge=.018)
    oval('Glimmer', head, (.103, -.122, 1.047), (.036, .022, .036), ivory)
    mark('Smile', head, [(-.114, -.856, -.204), (0, -.861, -.259),
                         (.114, -.856, -.204)], .023, turquoise)
    for side in (-1, 1):
        x = side * .286
        oval('Earpiece', head, (.943*side, 0, -.006), (.171, .275, .286), ivory, edge=.02)
        oval('Ear button', head, (1.08*side, 0, -.006), (.077, .156, .175), brass, edge=.013)
        eye = oval('Lens', head, (x, -.867, -.029), (.077, .043, .157), turquoise)
        animate(eye, 'scale', [(f, (.077, .043, v)) for f, v in
                               [(1,.157),(17,.157),(19,.021),(21,.157),(72,.157)]])
        oval('Cheek light', head, (side*.481, -.779, -.16), (.081,.042,.034), coral)
        oval('Knee', base, (x, 0, .37), (.117, .144, .224), night)
        oval('Boot', base, (x, -.074, .166), (.237, .304, .157), ivory, edge=.021)
        oval('Toe cap', base, (x, -.286, .171), (.193, .12, .106), enamel, edge=.013)
        arm = handle('Robot • reach', body, (.51*side, 0, .14))
        oval('Shoulder', arm, (0, 0, 0), (.138, .128, .138), night)
        mark('Arm', arm, [(0,0,0), (.147*side,0,-.149), (.198*side,-.09,-.365)], .085, night)
        oval('Mitt', arm, (.22*side,-.104,-.416), (.172,.181,.21), ivory, edge=.017)
        oval('Thumb', arm, (.125*side,-.212,-.354), (.074,.085,.096), ivory, edge=.01)
        if side == 1:
            animate(arm, 'rotation_euler', [(f, (0,a,0)) for f,a in
                    [(1,0),(14,0),(26,-98),(31,-77),(36,-103),(41,-78),(46,-98),(60,0),(72,0)]])
    animate(head, 'rotation_euler', [(1,(0,0,0)), (16,(0,0,0)), (27,(-6,-9,13)),
                                     (48,(-2,-6,8)), (60,(4,2,0)), (72,(0,0,0))])


ACTOR = 'FreeEditor • Character'


def settings(shape):
    scene.render.engine = 'BLENDER_EEVEE'
    scene.eevee.taa_render_samples = 12
    scene.eevee.use_shadows = False
    scene.render.fps, scene.render.fps_base = 24, 1
    scene.frame_start, scene.frame_end, scene.frame_step = 1, 72, 1
    scene.render.resolution_x, scene.render.resolution_y = ((1080,1920) if shape=='9:16' else (1920,1080))
    scene.render.resolution_percentage = 100
    scene.render.pixel_aspect_x = scene.render.pixel_aspect_y = 1
    scene.render.use_compositing = scene.render.use_sequencer = False
    scene.render.use_border = scene.render.use_multiview = False
    scene.render.film_transparent = False
    scene.render.filepath = '//output/'
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'
    scene.render.image_settings.color_depth = '8'
    scene.render.use_file_extension = True
    scene.view_settings.view_transform = 'Standard'
    scene.world = bpy.data.worlds.new('Backdrop')
    scene.world.color = (.05,.05,.05)


def portrait_light():
    # A pale camera background with subdued fill preserves the cel shadows.
    world = scene.world
    if bpy.app.version < (5,0,0):
        world.use_nodes = True
    tree = world.node_tree
    background = next(n for n in tree.nodes if n.type=='BACKGROUND')
    mix = tree.nodes.new('ShaderNodeMixRGB')
    mix.inputs[1].default_value = (.05,.05,.05,1)
    mix.inputs[2].default_value = rgb('E0EEFE')
    path = tree.nodes.new('ShaderNodeLightPath')
    tree.links.new(path.outputs['Is Camera Ray'],mix.inputs[0])
    tree.links.new(mix.outputs[0],background.inputs[0])


def new_scene(shape):
    global scene, ink
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    settings(shape)
    ink = paint('Ink', '282039')
    ink.use_backface_culling = True


def studio_camera():
    bpy.ops.object.light_add(type='SUN', location=(-3,-5,7))
    sun = bpy.context.object
    sun.name = 'Afternoon'
    sun.data.energy = 3
    sun.rotation_euler = Vector((.53,.55,-.85)).to_track_quat('-Z','Y').to_euler()
    bpy.ops.object.camera_add()
    scene.camera = bpy.context.object
    return scene.camera


def aim(camera, center, span, side=False):
    camera.data.type = 'ORTHO'
    camera.data.ortho_scale = span
    camera.data.clip_start = max(.0001, span*.001)
    camera.data.clip_end = max(100, span*12)
    camera.location = center + Vector((4,0,0) if side else (0,-4,0))*span
    camera.rotation_euler = (center-camera.location).to_track_quat('-Z','Y').to_euler()


def bounds(objects):
    deps = bpy.context.evaluated_depsgraph_get()
    points = []
    for obj in objects:
        if obj.type not in {'MESH','CURVE','SURFACE','FONT'} or obj.hide_render:
            continue
        ref = obj.evaluated_get(deps)
        if obj.type == 'CURVE':
            mesh = ref.to_mesh()
            try:
                points.extend(ref.matrix_world @ v.co for v in mesh.vertices)
            finally:
                ref.to_mesh_clear()
        else:
            points.extend(ref.matrix_world @ Vector(corner) for corner in ref.bound_box)
    if not points:
        raise ValueError('Provide a visible character with mesh or curve geometry.')
    lo = Vector(tuple(min(p[k] for p in points) for k in range(3)))
    hi = Vector(tuple(max(p[k] for p in points) for k in range(3)))
    size = max(hi-lo)
    if not .001 < size < 100000:
        raise ValueError('Use a character with finite, visible dimensions.')
    return (lo+hi)*.5, size


def load_model(path):
    global scene
    bpy.ops.wm.open_mainfile(filepath=str(path), load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    if (bpy.data.libraries or bpy.data.movieclips or bpy.data.sounds or bpy.data.texts
            or any(i.source in {'FILE','MOVIE','SEQUENCE','TILED'} and not i.packed_file for i in bpy.data.images)
            or any(bpy.utils.blend_paths(absolute=False, packed=False, local=True))):
        raise ValueError('Use a self-contained model with packed textures and no linked files, scripts or media.')


def character(directory, design, color, incoming):
    if design == 'custom':
        load_model(incoming)
        if len(bpy.data.scenes)!=1 or len(scene.view_layers)!=1:
            raise ValueError('Supply a single scene and a single view layer for this character.')
        settings('16:9')
        for obj in list(scene.objects):
            if obj.type in {'CAMERA','LIGHT'}:
                bpy.data.objects.remove(obj, do_unlink=True)
        if scene.animation_data:
            scene.animation_data_clear()
        scene.timeline_markers.clear()
    else:
        new_scene('16:9')
        if design == 'scout':
            buddy()
        elif design == 'pip':
            chick(color)
        elif design == 'robot':
            robot(color)
        else:
            raise ValueError('Unknown character design.')
        actor = bpy.data.collections.new(ACTOR)
        scene.collection.children.link(actor)
        for obj in list(scene.objects):
            actor.objects.link(obj)
            scene.collection.objects.unlink(obj)
    scene.name = 'Character'
    portrait_light()
    # The front reference deliberately omits the meadow's contact shadows.
    for obj in scene.objects:
        if design in {'pip','scout'} and obj.name in {'Shadow','Scout shadow'}:
            obj['meadow_shadow'] = True
            obj.hide_render = True
            obj.hide_viewport = True
    frame = 72 if design in {'pip','scout'} else 1
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    center, size = bounds(scene.objects)
    camera = studio_camera()
    camera.name = 'Character • reference'
    scene.render.resolution_x = scene.render.resolution_y = 768
    aim(camera, center, size*1.22)
    save_scene(directory / 'character.blend')
    for side, filename in [(False,'default.png'),(True,'side.png')]:
        aim(camera, center, size*1.22, side)
        scene.render.filepath = str(directory / filename)
        bpy.ops.render.render(write_still=True)


def cast(target, shape, motion, model):
    load_model(model)
    camera = scene.camera
    if not camera:
        raise ValueError('Missing character camera. Restore the saved design.')
    objects = [o for o in scene.objects if o.type not in {'CAMERA','LIGHT'}]
    center, size = bounds(objects)
    settings(shape)
    scene.name = 'Character • ' + motion
    portrait_light()
    # Parent only the roots. Bones, face controls, materials and original keys stay intact.
    pivot = handle('Performance • ' + motion, pos=center)
    bpy.context.view_layer.update()
    for obj in objects:
        if obj.parent is None:
            obj.parent = pivot
            obj.matrix_parent_inverse = pivot.matrix_world.inverted()
    if motion == 'turn':
        pivot.rotation_euler.z = 0
        pivot.keyframe_insert(data_path='rotation_euler',frame=1)
        pivot.rotation_euler.z = math.tau
        pivot.keyframe_insert(data_path='rotation_euler',frame=72)
    if motion == 'hop':
        for f in range(22,47):
            pivot.location.z = center.z + size*.27*(1-((f-34)/12)**2)
            pivot.keyframe_insert(data_path='location',frame=f)
    # Sample animated bounds for both aspect ratios so the move remains in shot.
    corners = []
    for f in [1,12,19,24,30,34,38,43,48,54,63,72]:
        scene.frame_set(f)
        mid, diameter = bounds(objects)
        extent = Vector((1,1,1))*diameter*.5
        corners.extend([mid-extent,mid+extent])
    lo = Vector(tuple(min(p[k] for p in corners) for k in range(3)))
    hi = Vector(tuple(max(p[k] for p in corners) for k in range(3)))
    size = max(hi-lo)
    aim(camera, (lo+hi)*.5, size*1.18*16/9)
    scene.frame_set(1)
    save_scene(target)


def add_starter(filename):
    with bpy.data.libraries.load(filename, link=False) as (src, dest):
        if ACTOR not in src.collections:
            raise ValueError('Missing starter character. Check your library.')
        dest.collections = [ACTOR]
    actor = dest.collections[0]
    scene.collection.children.link(actor)
    for obj in actor.objects:
        if obj.get('meadow_shadow'):
            obj.hide_render = obj.hide_viewport = False


def build(target, shape, scout, pip):
    new_scene(shape)
    portrait = shape == '9:16'
    scene.name = 'Scout, Pip and the firefly'
    scene.world.color = rgb('8DD9FF')[:3]
    garden()
    add_starter(scout)
    add_starter(pip)
    visitor()
    camera = studio_camera()
    camera.name = 'Camera • follow'
    scene.camera = camera
    camera.data.lens = 48
    for f, x, distance, z in [(1, -.66, 9.5, 1.6), (21, -.49, 9.24, 1.64), (29, 0, 9.48, 1.76),
                               (40, .85, 9.75, 1.71), (53, .7, 9.87, 1.78), (72, .03, 9.46, 1.68)]:
        if portrait:
            distance = 12.9 if f < 60 else 11.65
        camera.location = (x, -distance, 2.57)
        camera.rotation_euler = (Vector((0 if f < 30 else .09, 0, z))-camera.location).to_track_quat('-Z','Y').to_euler()
        camera.keyframe_insert(data_path='location', frame=f)
        camera.keyframe_insert(data_path='rotation_euler', frame=f)
    for name, f in [('Visitor', 1), ('Double take', 17), ('Jump', 42), ('Landing', 54), ('Friends', 61)]:
        scene.timeline_markers.new(name, frame=f)
    scene.frame_set(17)
    save_scene(target)


def save_scene(target):
    for area in bpy.context.screen.areas:
        if area.type == 'VIEW_3D':
            view = area.spaces.active
            view.region_3d.view_perspective = 'CAMERA'
            view.overlay.show_overlays = False
            view.shading.color_type = 'MATERIAL'
            view.shading.show_backface_culling = True
    if target.exists():
        raise FileExistsError('Choose a new project name.')
    bpy.ops.wm.save_as_mainfile(filepath=str(target), check_existing=False)


def render(action, source, directory, moment):
    # Load only the user's own local scene. Never execute embedded scripts.
    bpy.ops.wm.open_mainfile(filepath=str(source), load_ui=False, use_scripts=False)
    s = bpy.context.scene
    if (not s.camera or s.render.engine != 'BLENDER_EEVEE' or s.frame_start != 1
            or s.render.fps != 24 or s.render.fps_base != 1 or not 1 <= s.frame_end <= 720):
        raise ValueError('Use an EEVEE camera scene at 24 fps, starting at frame 1, up to 30 seconds.')
    if bpy.data.libraries or any(i.source == 'FILE' and not i.packed_file for i in bpy.data.images):
        raise ValueError('Keep the scene self-contained. Pack textures into the blend file.')
    shape = (s.render.resolution_x, s.render.resolution_y)
    if shape not in [(1920, 1080), (1080, 1920)]:
        raise ValueError('Keep the original 1920 by 1080 or 1080 by 1920 resolution.')
    if action == 'inspect':
        print('FREEEDITOR ' + json.dumps(dict(width=shape[0], height=shape[1], frames=s.frame_end)))
        return
    s.render.use_compositing = False
    s.render.use_sequencer = False
    s.render.use_border = False
    s.render.use_multiview = False
    s.render.film_transparent = False
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGB'
    s.render.image_settings.color_depth = '8'
    s.render.use_file_extension = True
    s.render.use_overwrite = False
    s.render.use_placeholder = False
    s.render.resolution_percentage = 100 if action == 'finish' else 50
    if action != 'finish':
        s.eevee.taa_render_samples = 4
    if action == 'frame':
        index = 1 + int(float(moment)*24)
        if not 1 <= index <= s.frame_end:
            raise ValueError('Choose a time inside this scene.')
        s.frame_set(index)
        s.render.filepath = str(directory / 'still.png')
        bpy.ops.render.render(write_still=True)
    else:
        s.frame_end = min(s.frame_end, int(moment))
        s.render.filepath = str(directory / 'shot-')
        bpy.ops.render.render(animation=True)


if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--')+1:]
    action, source = args[0], Path(args[1])
    if action == 'start':
        build(source, args[2], args[3], args[4])
    elif action == 'save-character':
        character(source, args[2], args[3], args[4])
    elif action == 'cast':
        cast(source, args[2], args[3], args[4])
    elif action in {'frame', 'inspect', 'preview', 'finish'}:
        render(action, source, Path(args[2]), args[3])
    else:
        raise ValueError('Unknown Blender operation.')
