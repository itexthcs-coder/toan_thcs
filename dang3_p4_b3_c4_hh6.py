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

def bt_dang3_p4_b3_c4_hh6(self):
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)]
    de, h, ad = random.choice(triples)
    ab = randint(6, 14)
    cd = ab + 2 * de
    s_thang = ((ab + cd) * h) // 2
    s_hcn = ab * h
    cv = ab + cd + 2 * ad

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0); \\coordinate (E) at (0.9,0); \\coordinate (F) at (2.9,0); \\coordinate (C) at (3.8,0);\n'
        '\\coordinate (A) at (0.9,2.0); \\coordinate (B) at (2.9,2.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(E) (B)--(F);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$}; \\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (E) circle (1pt) node[below] {$E$}; \\fill (F) circle (1pt) node[below] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình thang cân $ABCD$ ($AB // CD$, $AB < CD$) có diện tích bằng $%s\\text{ cm}^2$, chiều cao $AE = %s\\text{ cm}$, '
        'cạnh bên $AD = %s\\text{ cm}$. Biết đáy lớn $CD$ dài hơn đáy nhỏ $AB$ là $%s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng độ dài hai đáy, từ đó tìm độ dài đáy nhỏ $AB$ và đáy lớn $CD$.\n'
        '\\item Tính chu vi hình thang cân $ABCD$ và diện tích hình chữ nhật $ABFE$ (với $AE, BF$ là hai đường cao vuông góc với $CD$).\n'
        '\\end{enumEX}' % (s_thang, h, ad, 2 * de, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng độ dài hai đáy của hình thang cân là: $AB + CD = (2 \\cdot %s) : %s = %s\\text{ (cm)}$.\\\\\n'
        'Vì $CD - AB = %s\\text{ (cm)}$ nên độ dài đáy nhỏ là: $AB = (%s - %s) : 2 = %s\\text{ (cm)}$.\\\\\n'
        'Độ dài đáy lớn là: $CD = %s + %s = %s\\text{ (cm)}$.\n'
        '\\item Vì $ABCD$ là hình thang cân nên $BC = AD = %s\\text{ cm}$.\\\\\n'
        'Chu vi hình thang cân $ABCD$ là: $%s + %s + 2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Hình chữ nhật $ABFE$ có chiều dài $AB = %s\\text{ cm}$ và chiều rộng $AE = %s\\text{ cm}$ nên diện tích là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}' % (s_thang, h, ab + cd, 2 * de, ab + cd, 2 * de, ab, ab, 2 * de, cd, ad, ab, cd, ad, cv, ab, h, ab, h, s_hcn)
    )
    return pack_essay(noidungcauhoi, loigiai)
