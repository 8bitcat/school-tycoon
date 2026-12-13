# -*- coding: utf-8 -*-
"""Rumsscener for att se att skala och stil hor ihop."""
import os
from preview import Scene, PV


def classroom():
    s = Scene(10, 12)
    s.wall('wall_outer', 0, 9, 0)
    # klassrum 8x6: golv rad 2..7, vagg rad 1
    s.wall('wall_class', 1, 8, 1)
    s.wall('wall_outer', 0, 0, 1); s.wall('wall_outer', 9, 9, 1)
    s.floor('wood', 1, 2, 8, 7)
    s.over('wall_window', 1, 1); s.over('wall_window', 8, 1)
    s.obj('blackboard', 4, 1); s.obj('clock', 6, 1, 4); s.obj('noticeboard', 2, 1, 6)
    s.obj('shelf_low', 1, 2); s.obj('globe', 8, 2); s.obj('teacher_desk', 4, 3)
    for ty in (5, 6):
        for tx in (2, 3, 4, 6, 7):
            s.obj('desk_student', tx, ty)
    s.obj('plant', 8, 7); s.obj('bookstack', 1, 7)
    # korridor nedanfor
    s.wall('wall_corridor', 0, 9, 8)
    s.over('wall_door_closed', 2, 8); s.over('wall_door_open', 7, 8)
    s.floor('corridor', 0, 9, 9, 11)
    for i, n in enumerate(['locker_red', 'locker_blue', 'locker_green', 'locker_red']):
        s.obj(n, 3 + i, 9)
    s.obj('water_fountain', 0, 9); s.obj('trash_bin', 1, 9); s.obj('vending', 8, 9); s.obj('plant', 9, 9)
    s.obj('bench', 4, 11); s.obj('clock', 0, 8); s.obj('noticeboard', 9, 8)
    return s.render(os.path.join(PV, 'a-scene-classroom.png'))


def rooms():
    s = Scene(22, 21)

    def room(x, y, w, wall, floor, wallobjs, objs, variants='ab'):
        s.wall(wall, x, x + w - 1, y)
        s.floor(floor, x, y + 1, x + w - 1, y + 4, variants)
        for n, tx, dx in wallobjs:
            if n.startswith('wall_'):
                s.over(n, x + tx, y)
            else:
                s.obj(n, x + tx, y, dx)
        for n, tx, ty in objs:
            s.obj(n, x + tx, y + ty)

    room(0, 0, 5, 'wall_nurse', 'tile_white', [('eye_chart', 2, 0), ('wall_window', 4, 0)],
         [('nurse_bed', 0, 3), ('med_cabinet', 1, 1), ('sink', 3, 1), ('plant', 4, 4), ('nurse_bed', 3, 4)])
    room(5, 0, 6, 'wall_office', 'carpet_blue', [('diploma', 2, 0), ('diploma', 3, 0), ('wall_window', 5, 0)],
         [('trophy_case', 0, 1), ('flag_stand', 1, 1), ('principal_desk', 2, 2), ('armchair', 2, 4), ('plant', 5, 1), ('bookshelf_tall', 4, 1)])
    room(11, 0, 5, 'wall_psych', 'carpet_green', [('painting_calm', 1, 0), ('wall_window', 3, 0)],
         [('couch', 0, 2), ('armchair', 3, 3), ('floor_lamp', 2, 1), ('plant', 4, 1), ('bookstack', 4, 4)])
    room(16, 0, 6, 'wall_counsel', 'carpet_red', [('noticeboard', 1, 0), ('wall_window', 4, 0), ('painting_calm', 2, 0)],
         [('round_table', 1, 3), ('beanbag', 4, 2), ('beanbag', 5, 3), ('toy_shelf', 0, 1), ('plant', 5, 1), ('toy_shelf', 3, 1)])
    room(0, 5, 6, 'wall_lab', 'lab', [('whiteboard', 1, 0), ('clock', 4, 0)],
         [('lab_bench', 0, 2), ('lab_bench_2', 3, 2), ('computer_desk', 5, 1), ('bookstack', 0, 4), ('computer_desk', 3, 4), ('trash_bin', 5, 4)])
    room(6, 5, 6, 'wall_staff', 'staff', [('noticeboard', 2, 0), ('clock', 3, 0), ('wall_window', 5, 0)],
         [('fridge', 0, 1), ('coffee_machine', 1, 1), ('sofa_staff', 3, 2), ('staff_table', 1, 4), ('plant', 5, 4)])
    room(12, 5, 4, 'wall_toilet', 'tile_blue', [],
         [('toilet_stall', 0, 1), ('toilet_stall', 1, 1), ('sink', 3, 1), ('trash_bin', 3, 3), ('toilet_stall', 2, 1)])
    room(16, 5, 6, 'wall_library', 'carpet_blue', [('wall_window', 5, 0)],
         [('bookshelf_tall', 0, 1), ('bookshelf_tall', 1, 1), ('bookshelf_tall', 2, 1), ('bookshelf_tall', 3, 1),
          ('reading_table', 1, 3), ('armchair', 4, 4), ('floor_lamp', 5, 3), ('shelf_low', 4, 1)])
    room(0, 10, 8, 'wall_cafe', 'checker', [('wall_window', 1, 0), ('clock', 5, 0), ('wall_window', 6, 0)],
         [('food_counter', 2, 1), ('food_counter', 4, 1), ('cafe_table', 0, 3), ('cafe_table', 3, 3), ('cafe_table', 6, 3), ('vending', 7, 1),
          ('trash_bin', 0, 1), ('cafe_table', 3, 4)])
    room(8, 10, 7, 'wall_corridor', 'corridor', [('wall_door_closed', 0, 0), ('noticeboard', 5, 0), ('wall_door_open', 6, 0)],
         [('reception_desk', 2, 2), ('bench', 1, 4), ('plant', 4, 1), ('locker_blue', 1, 1), ('water_fountain', 5, 1), ('trash_bin', 6, 4), ('bench', 4, 4)])
    room(15, 10, 7, 'wall_class', 'plot', [], [], variants='a')
    # utomhus
    s.wall('wall_outer', 0, 21, 15)
    for x in (2, 4, 16, 18):
        s.over('wall_window', x, 15)
    s.over('wall_door_closed', 10, 15)
    s.floor('grass', 0, 16, 21, 20, 'aabbc')
    s.floor('paving', 8, 16, 13, 20)
    s.obj('tree', 0, 18); s.obj('tree', 19, 19); s.obj('bush', 3, 16); s.obj('bush', 5, 16); s.obj('flowerbed', 6, 16); s.obj('flowerbed', 15, 16)
    s.obj('bike_rack', 3, 19); s.obj('school_sign', 14, 19); s.obj('flagpole', 7, 18); s.obj('bench', 9, 19); s.obj('bush', 17, 17)
    s.obj('trash_bin', 13, 16); s.obj('flowerbed', 16, 20)
    return s.render(os.path.join(PV, 'a-scene-rooms.png'))


def build():
    classroom(); rooms()


if __name__ == '__main__':
    build()
