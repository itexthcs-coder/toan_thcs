# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang17_p4_b3_c9_hh8(self):
    # Dạng 17: Ứng dụng thực tế - Khoảng cách theo đường chim bay giữa hai tàu di chuyển theo hai hướng vuông góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Chọn vận tốc v1, v2 theo tỉ lệ bộ ba Pythagore và thời gian t (giờ)
        configs = [
            (24, 18, 30, 2, 30),   # t = 2,5h -> d1 = 60, d2 = 45, d = 75
            (16, 12, 20, 1, 30),   # t = 1,5h -> d1 = 24, d2 = 18, d = 30
            (24, 10, 26, 2, 30),   # t = 2,5h -> d1 = 60, d2 = 25, d = 65
            (30, 16, 34, 1, 30),   # t = 1,5h -> d1 = 45, d2 = 24, d = 51
            (15, 8, 17, 2, 0),     # t = 2h   -> d1 = 30, d2 = 16, d = 34
            (20, 15, 25, 3, 0)     # t = 3h   -> d1 = 60, d2 = 45, d = 75
        ]
        v1, v2, v_hop, gio, phut = random.choice(configs)
        gio_xp = random.choice([6, 7, 8, 9])
        gio_den = gio_xp + gio
        t_val = gio + phut / 60.0
        t_str = '%s,%s' % (gio, 5) if phut == 30 else '%s' % gio
        t_gio_phut = '%s giờ %s phút' % (gio, phut) if phut > 0 else '%s giờ' % gio
        thoi_diem_den = '%s giờ %s phút' % (gio_den, phut) if phut > 0 else '%s giờ' % gio_den

        d1 = int(round(v1 * t_val))
        d2 = int(round(v2 * t_val))
        dist = int(round(v_hop * t_val))

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (3.2,0);\n'
            '\\coordinate (B) at (0,2.4);\n'
            '\\draw[line width=1pt, ->] (O)--(3.8,0) node[right] {Đông};\n'
            '\\draw[line width=1pt, ->] (O)--(0,3.0) node[above] {Bắc};\n'
            '\\draw[line width=1pt, dashed] (A)--(B);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Hai chiếc tàu thủy cùng xuất phát từ một bến cảng $O$ lúc $%s$ giờ sáng. Tàu thứ nhất chạy thẳng theo hướng Đông với vận tốc không đổi là $%s\\text{ km/h}$. Tàu thứ hai chạy thẳng theo hướng Bắc với vận tốc không đổi là $%s\\text{ km/h}$.\\
a) Tính quãng đường mỗi tàu đi được tính đến lúc %s sáng cùng ngày.\\
b) Hỏi đến thời điểm đó, khoảng cách theo đường chim bay giữa hai tàu là bao nhiêu kilômét?'''
            % (gio_xp, v1, v2, thoi_diem_den)
        )

        loigiai = (
            '''%s
Thời gian hai tàu đã di chuyển từ lúc $%s$ giờ sáng đến lúc %s sáng là:\\
$t = %s = %s\\text{ (giờ)}$.
\\begin{enumEX}[a)]{1}
\\item Quãng đường tàu thứ nhất đi được theo hướng Đông (đoạn $OA$) là:\\
$OA = v_1 \\cdot t = %s \\cdot %s = %s\\text{ (km)}$.\\
Quãng đường tàu thứ hai đi được theo hướng Bắc (đoạn $OB$) là:\\
$OB = v_2 \\cdot t = %s \\cdot %s = %s\\text{ (km)}$.
\\item Vì hướng Đông và hướng Bắc vuông góc với nhau nên tam giác $OAB$ vuông tại $O$.\\
Áp dụng định lí Pythagore cho tam giác $OAB$ vuông tại $O$, ta có:\\
$AB^2 = OA^2 + OB^2 = %s^2 + %s^2 = %s + %s = %s$.\\
Suy ra $AB = %s\\text{ km}$.\\
Vậy khoảng cách theo đường chim bay giữa hai tàu lúc %s là $%s\\text{ km}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                gio_xp, thoi_diem_den,
                t_gio_phut, t_str,
                v1, t_str, d1,
                v2, t_str, d2,
                d1, d2, d1**2, d2**2, dist**2,
                dist,
                thoi_diem_den, dist
            )
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) +
               '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content


if __name__ == '__main__':
    print(bt_dang17_p4_b3_c9_hh8(None))
