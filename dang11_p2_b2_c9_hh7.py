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

def bt_dang11_p2_b2_c9_hh7(self):
    bc = random.choice([8, 10, 12])
    half_bc = bc // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (H) at (2.2,0);\n'
        '\\coordinate (A) at (2.2,3.0);\n'
        '\\coordinate (E) at (0.77,1.05);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (H)--(E);\n'
        '\\draw[line width=1pt] (2.45,0)--(2.45,0.25)--(2.2,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (E) circle (1pt) node[above left] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho tam giác cân $ABC$ ($AB = AC$) có cạnh đáy $BC = %s\\text{ cm}$ và đường cao $AH$ ($H \\in BC$). Kẻ $HE \\perp AB$ tại $E$ ($E$ nằm giữa $A$ và $B$). Xét tính đúng sai của các khẳng định sau: %s' % (bc, tikz))

    list_nb_da_1 = [
        '\\True Khoảng cách từ điểm $H$ đến đường thẳng $AB$ là $HE$',
        'Khoảng cách từ điểm $H$ đến đường thẳng $AB$ là $HB$'
    ]
    loigiai_nb_1 = ('Vì $HE \\perp AB$ tại $E$ nên độ dài đoạn thẳng $HE$ là khoảng cách từ điểm $H$ đến đường thẳng $AB$.')

    list_th_da_1 = [
        '\\True $\\Delta AHB = \\Delta AHC$ (cạnh huyền - cạnh góc vuông), suy ra $HB = HC = %s\\text{ cm}$' % half_bc,
        '$H$ không phải là trung điểm của đoạn thẳng $BC$'
    ]
    loigiai_th_1 = ('Hai tam giác vuông $\\Delta AHB$ và $\\Delta AHC$ (vuông tại $H$) có $AB = AC$ và $AH$ chung nên $\\Delta AHB = \\Delta AHC$ (ch-cgv), suy ra $HB = HC = \\dfrac{%s}{2} = %s\\text{ cm}$.' % (bc, half_bc))

    list_vd_da_1 = [
        '\\True $HE < %s\\text{ cm}$ và $HE < AH < AB$' % half_bc,
        '$HE > HB = %s\\text{ cm}$' % half_bc
    ]
    loigiai_vd_1 = ('Trong $\\Delta HEB$ vuông tại $E$, $HE < HB = %s\\text{ cm}$. Trong $\\Delta AHE$ vuông tại $E$ có $HE < AH$, mà trong $\\Delta AHB$ vuông tại $H$ có $AH < AB$, nên $HE < AH < AB$.' % half_bc)

    list_vdc_da_1 = [
        '\\True Kẻ thêm $HF \\perp AC$ ($F \\in AC$), ta có $HE = HF$ và $2HE < %s\\text{ cm}$' % bc,
        'Kẻ thêm $HF \\perp AC$ ($F \\in AC$), ta có $HE + HF > %s\\text{ cm}$' % bc
    ]
    loigiai_vdc_1 = ('Vì $\\Delta AHB = \\Delta AHC$ nên $\\widehat{B} = \\widehat{C}$, kết hợp $HB = HC$ suy ra $\\Delta HEB = \\Delta HFC$ (cạnh huyền - góc nhọn) $\\Rightarrow HE = HF$. Vì $HE < HB = %s\\text{ cm}$ nên $2HE < 2 \\cdot %s = %s\\text{ cm}$.' % (half_bc, half_bc, bc))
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
