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

def bt_dang10_p2_b2_c9_hh7(self):
    h = random.choice([4, 5, Decimal('4.5')])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L1) at (-0.6,2.2);\n'
        '\\coordinate (R1) at (4.8,2.2);\n'
        '\\coordinate (L2) at (-0.6,0);\n'
        '\\coordinate (R2) at (4.8,0);\n'
        '\\coordinate (A) at (1.0,2.2);\n'
        '\\coordinate (H) at (1.0,0);\n'
        '\\coordinate (K) at (3.0,2.2);\n'
        '\\coordinate (B) at (3.0,0);\n'
        '\\coordinate (M) at (4.1,0);\n'
        '\\draw[line width=1pt] (L1)--(R1) (L2)--(R2) (A)--(H) (B)--(K) (A)--(M);\n'
        '\\draw[line width=1pt] (1.25,0)--(1.25,0.25)--(1,0.25) (2.75,2.2)--(2.75,1.95)--(3,1.95);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (K) circle (1pt) node[above] {$K$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\node[left] at (L1) {$a$};\n'
        '\\node[left] at (L2) {$b$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho hai đường thẳng song song $a // b$. Lấy $A \\in a$, kẻ $AH \\perp b$ ($H \\in b$) biết $AH = %s\\text{ cm}$. Lấy $B \\in b$ ($B \\neq H$), kẻ $BK \\perp a$ ($K \\in a$), và lấy $M \\in b$ ($M \\neq H$). Xét tính đúng sai của các khẳng định sau: %s'
                     % (fmt_num(h), tikz))

    list_nb_da_1 = [
        '\\True Khoảng cách từ điểm $A$ đến đường thẳng $b$ bằng $%s\\text{ cm}$' % fmt_num(h),
        'Khoảng cách từ điểm $A$ đến đường thẳng $b$ bằng độ dài đoạn $AB$'
    ]
    loigiai_nb_1 = ('Vì $AH \\perp b$ tại $H$ nên khoảng cách từ $A$ đến $b$ là $AH = %s\\text{ cm}$.' % fmt_num(h))

    list_th_da_1 = [
        '\\True $AB > %s\\text{ cm}$ và $AM > %s\\text{ cm}$' % (fmt_num(h), fmt_num(h)),
        'Có thể xảy ra $AM = %s\\text{ cm}$ khi $M \\neq H$' % fmt_num(h)
    ]
    loigiai_th_1 = ('Từ $A$ đến $b$, $AH$ là đường vuông góc còn $AB, AM$ là các đường xiên ($B, M \\neq H$) nên $AB > AH = %s\\text{ cm}$ và $AM > AH = %s\\text{ cm}$.' % (fmt_num(h), fmt_num(h)))

    list_vd_da_1 = [
        '\\True $BK = AH = %s\\text{ cm}$ (vì $\\Delta AHB = \\Delta BKA$ theo trường hợp cạnh huyền - góc nhọn)' % fmt_num(h),
        '$BK \\neq AH$ vì $B$ và $H$ là hai điểm phân biệt'
    ]
    loigiai_vd_1 = ('Vì $a // b$ nên $\\widehat{KAB} = \\widehat{HBA}$ (hai góc so le trong, với $K, A \\in a$ và $H, B \\in b$). Xét hai tam giác vuông $\\Delta AHB$ (vuông tại $H$) và $\\Delta BKA$ (vuông tại $K$) có $AB$ chung và $\\widehat{HBA} = \\widehat{KAB}$, suy ra $\\Delta AHB = \\Delta BKA$ (cạnh huyền - góc nhọn), do đó $BK = AH = %s\\text{ cm}$.' % fmt_num(h))

    list_vdc_da_1 = [
        '\\True Nếu $HB = %s\\text{ cm}$ và $HM = %s\\text{ cm}$ thì $AB < AM$' % (fmt_num(h - 1), fmt_num(h + 2)),
        'Nếu $HB = %s\\text{ cm}$ và $HM = %s\\text{ cm}$ và $B, M$ cùng phía đối với $H$ thì $AB > AM$' % (fmt_num(h - 1), fmt_num(h + 2))
    ]
    loigiai_vdc_1 = ('Nếu $B$ và $M$ cùng phía đối với $H$ thì $HB < HM \\Rightarrow B$ nằm giữa $H$ và $M \\Rightarrow AB < AM$. Nếu $B$ và $M$ khác phía đối với $H$, lấy $B\' \\in HM$ với $HB\' = HB$, khi đó $AB = AB\' < AM$. Trong cả hai trường hợp đều có $AB < AM$.')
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
