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

def bt_dang14_p2_b4_c9_hh7(self):
    ab, ac, bc = random.choice([(5, 9, 10), (6, 10, 12), (4, 8, 9)])
    half_bc = Fraction(bc, 2)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (5.0,0);\n'
        '\\coordinate (M) at (2.5,0);\n'
        '\\coordinate (D) at (1.9,0);\n'
        '\\coordinate (A) at (1.3,2.7);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (A)--(M);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Kẻ đường trung tuyến $AM$ và đường phân giác $AD$ ($M, D \\in BC$). Xét tính đúng sai của các khẳng định sau: %s' % (ab, ac, bc, tikz))

    list_nb_da_1 = [
        '\\True Độ dài đoạn thẳng $BM = MC = %s\\text{ cm}$' % fmt_num(Decimal(str(float(half_bc)))),
        'Độ dài đoạn thẳng $BM$ nhỏ hơn $MC$'
    ]
    loigiai_nb_1 = ('Vì $AM$ là đường trung tuyến ứng với cạnh $BC$ nên $M$ là trung điểm $BC$, suy ra $BM = MC = \\dfrac{%s}{2} = %s\\text{ cm}$.' % (bc, fmt_num(Decimal(str(float(half_bc))))))

    list_th_da_1 = [
        '\\True Hai góc ở đường trung tuyến thỏa mãn $\\widehat{MAC} < \\widehat{MAB}$',
        'Hai góc ở đường trung tuyến thỏa mãn $\\widehat{MAC} > \\widehat{MAB}$'
    ]
    loigiai_th_1 = ('Trên tia đối của tia $MA$ lấy $E$ sao cho $ME = MA$. Khi đó $CE = AB = %s < %s = AC$, trong $\\Delta ACE$ suy ra $\\widehat{CAE} < \\widehat{CEA} = \\widehat{MAB}$, tức $\\widehat{MAC} < \\widehat{MAB}$.' % (ab, ac))

    list_vd_da_1 = [
        '\\True Điểm $D$ nằm giữa $B$ và $M$',
        'Điểm $M$ nằm giữa $B$ và $D$'
    ]
    loigiai_vd_1 = ('Vì $\\widehat{MAC} < \\widehat{MAB}$ và $\\widehat{MAC} + \\widehat{MAB} = \\widehat{BAC}$ nên $\\widehat{MAC} < \\dfrac{\\widehat{BAC}}{2} < \\widehat{MAB}$. Mà $\\widehat{BAD} = \\dfrac{\\widehat{BAC}}{2} < \\widehat{MAB}$, nên tia $AD$ nằm giữa $AB$ và $AM$, tức $D$ nằm giữa $B$ và $M$.')

    list_vdc_da_1 = [
        '\\True $BD < %s\\text{ cm} < DC$' % fmt_num(Decimal(str(float(half_bc)))),
        '$BD > DC$'
    ]
    loigiai_vdc_1 = ('Vì $D$ nằm giữa $B$ và $M$ nên $BD < BM = %s\\text{ cm} = MC < DC$.' % fmt_num(Decimal(str(float(half_bc)))))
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
