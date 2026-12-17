# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang18_p2_b2_c9_hh7(self):
    h = random.choice([12, 15, 18])
    hb = random.choice([8, 10])
    hc = hb + random.choice([4, 6])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-2.4,0);\n'
        '\\coordinate (R) at (3.6,0);\n'
        '\\coordinate (B) at (-1.4,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (K) at (1.4,0);\n'
        '\\coordinate (C) at (2.8,0);\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(B) (A)--(H) (A)--(C);\n'
        '\\draw[line width=1pt, dashed] (A)--(K);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (K) circle (1pt) node[below] {$K$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một trạm biến áp $A$ nằm ngoài trục đường thẳng $d$ một khoảng $AH = %s\\text{ m}$ ($AH \\perp d$ tại $H$). Hai cột điện $B$ và $C$ nằm trên đường $d$ về hai phía khác nhau đối với $H$, cách $H$ các khoảng $HB = %s\\text{ m}$ và $HC = %s\\text{ m}$. Xét tính đúng sai của các khẳng định sau: %s'
                     % (h, hb, hc, tikz))

    list_nb_da_1 = [
        '\\True Khoảng cách từ trạm biến áp $A$ đến đường thẳng $d$ bằng $%s\\text{ m}$' % h,
        'Khoảng cách từ trạm biến áp $A$ đến đường thẳng $d$ là tổng $HB + HC$'
    ]
    loigiai_nb_1 = ('Vì $AH \\perp d$ tại $H$ nên khoảng cách từ $A$ đến đường thẳng $d$ là $AH = %s\\text{ m}$.' % h)

    list_th_da_1 = [
        '\\True Một cuộn dây điện dài đúng $%s\\text{ m}$ không thể kéo thẳng từ trạm $A$ đến cột $B$ hoặc cột $C$' % h,
        'Cuộn dây điện dài $%s\\text{ m}$ đủ để kéo thẳng từ $A$ đến cột $B$' % h
    ]
    loigiai_th_1 = ('Vì $AB > AH = %s\\text{ m}$ và $AC > AH = %s\\text{ m}$ (đường xiên lớn hơn đường vuông góc) nên dây dài $%s\\text{ m}$ không thể nối từ $A$ tới $B$ hay $C$.' % (h, h, h))

    list_vd_da_1 = [
        '\\True Kéo dây từ $A$ đến cột $B$ tốn ít dây hơn so với kéo dây từ $A$ đến cột $C$ (tức $AB < AC$)',
        'Kéo dây từ $A$ đến cột $C$ tốn ít dây hơn so với kéo dây từ $A$ đến cột $B$ (tức $AC < AB$)'
    ]
    loigiai_vd_1 = ('Trên tia $HC$ lấy điểm $K$ sao cho $HK = HB = %s\\text{ m}$. Khi đó $\\Delta AHB = \\Delta AHK$ (c.g.c) $\\Rightarrow AB = AK$. Vì $HK < HC$ nên $K$ nằm giữa $H$ và $C$, suy ra $\\widehat{AKC}$ tù $\\Rightarrow AK < AC$, hay $AB < AC$.' % hb)

    list_vdc_da_1 = [
        '\\True Tổng chiều dài hai đoạn dây $AB + AC$ luôn lớn hơn $%s\\text{ m}$' % (2 * h),
        'Tổng chiều dài hai đoạn dây $AB + AC$ luôn nhỏ hơn $%s\\text{ m}$' % (2 * h)
    ]
    loigiai_vdc_1 = ('Vì $AB > %s\\text{ m}$ và $AC > %s\\text{ m}$ nên $AB + AC > 2 \\cdot %s = %s\\text{ m}$.' % (h, h, h, 2 * h))
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip(answers, [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
