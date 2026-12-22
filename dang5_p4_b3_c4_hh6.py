# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        s = format((Decimal(val.numerator) / Decimal(val.denominator)).normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_essay(noidungcauhoi, loigiai):
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

def bt_dang5_p4_b3_c4_hh6(self):
    triples = [
        (6, 8, 5),
        (12, 16, 10),
        (18, 24, 15),
        (24, 32, 20),
        (30, 40, 25),
    ]
    d1, d2, c = random.choice(triples)
    oa = d1 // 2
    ob = d2 // 2
    s_tg = (oa * ob) // 2
    s_thoi = (d1 * d2) // 2
    cv = 4 * c
    h_val = Fraction(s_thoi, c)
    h_str = fmt_num(h_val)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-2.0,0); \\coordinate (C) at (2.0,0);\n'
        '\\coordinate (B) at (0,1.2); \\coordinate (D) at (0,-1.2); \\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C) (B)--(D);\n'
        '\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n'
        '\\fill (A) circle (1pt) node[left] {$A$}; \\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$}; \\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình thoi $ABCD$ có hai đường chéo $AC = %s\\text{ cm}$, $BD = %s\\text{ cm}$ vuông góc và cắt nhau tại trung điểm $O$ của mỗi đường. '
        'Biết độ dài cạnh hình thoi là $AB = %s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính diện tích tam giác vuông $OAB$, từ đó tính diện tích hình thoi $ABCD$ bằng hai cách (dùng $4$ lần diện tích $\\Delta OAB$ và dùng công thức tính theo hai đường chéo).\n'
        '\\item Tính chu vi hình thoi $ABCD$ và chiều cao tương ứng với cạnh $BC$ của hình thoi đó.\n'
        '\\end{enumEX}' % (d1, d2, c, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $O$ là trung điểm hai đường chéo nên $OA = %s : 2 = %s\\text{ (cm)}$ và $OB = %s : 2 = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích tam giác vuông $OAB$ là: $S_{\\Delta OAB} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Cách 1: Hình thoi $ABCD$ được ghép bởi $4$ tam giác vuông bằng nhau nên $S_{ABCD} = 4 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Cách 2: Áp dụng công thức hai đường chéo, $S_{ABCD} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Chu vi hình thoi $ABCD$ là: $C = 4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Coi hình thoi là hình bình hành có cạnh đáy $BC = %s\\text{ cm}$, chiều cao $h$ của hình thoi là: $h = %s : %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (d1, oa, d2, ob, oa, ob, s_tg, s_tg, s_thoi, d1, d2, s_thoi, c, cv, c, s_thoi, c, h_str)
    )
    return pack_essay(noidungcauhoi, loigiai)
