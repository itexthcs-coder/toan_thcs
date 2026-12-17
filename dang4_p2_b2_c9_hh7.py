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

def bt_dang4_p2_b2_c9_hh7(self):
    hm = random.choice([3, 4, Decimal('2.5')])
    hn = hm + random.choice([2, 3])
    am = random.choice([5, 6, 7])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-2.4,0);\n'
        '\\coordinate (R) at (3.6,0);\n'
        '\\coordinate (M) at (-1.4,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (K) at (1.4,0);\n'
        '\\coordinate (N) at (2.8,0);\n'
        '\\coordinate (A) at (0,2.5);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(M) (A)--(H) (A)--(N);\n'
        '\\draw[line width=1pt, dashed] (A)--(K);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (K) circle (1pt) node[below] {$K$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH$ ($H \\in d$). Lấy hai điểm $M, N$ thuộc $d$ nằm ở hai phía khác nhau đối với $H$ sao cho $HM = %s\\text{ cm}$, $HN = %s\\text{ cm}$. Trên tia $HN$ lấy điểm $K$ sao cho $HK = HM$. Biết $AM = %s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau: %s'
                     % (fmt_num(hm), fmt_num(hn), am, tikz))

    list_nb_da_1 = [
        '\\True Đường vuông góc $AH$ ngắn hơn cả hai đường xiên $AM$ và $AN$',
        'Độ dài $AH$ có thể bằng hoặc lớn hơn $AM$'
    ]
    loigiai_nb_1 = ('Theo định lí quan hệ giữa đường vuông góc và đường xiên, $AH$ ngắn nhất nên $AH < AM$ và $AH < AN$.')

    list_th_da_1 = [
        '\\True $\\Delta AHM = \\Delta AHK$ (cạnh - góc - cạnh) và $AK = %s\\text{ cm}$' % am,
        '$\\Delta AHM$ không bằng $\\Delta AHK$ nên $AK \\neq %s\\text{ cm}$' % am
    ]
    loigiai_th_1 = ('Hai tam giác vuông $\\Delta AHM$ và $\\Delta AHK$ (vuông tại $H$) có $AH$ chung và $HM = HK$ nên $\\Delta AHM = \\Delta AHK$ (c.g.c), suy ra $AK = AM = %s\\text{ cm}$.' % am)

    list_vd_da_1 = [
        '\\True $K$ nằm giữa $H$ và $N$, từ đó suy ra $AN > %s\\text{ cm}$' % am,
        '$N$ nằm giữa $H$ và $K$, từ đó suy ra $AN < %s\\text{ cm}$' % am
    ]
    loigiai_vd_1 = ('Trên tia $HN$, vì $HK = %s\\text{ cm} < %s\\text{ cm} = HN$ nên $K$ nằm giữa $H$ và $N$. Góc $\\widehat{AKN}$ tù (kề bù với góc nhọn $\\widehat{AKH}$) nên $AN > AK = %s\\text{ cm}$.' % (fmt_num(hm), fmt_num(hn), am))

    list_vdc_da_1 = [
        '\\True Số đo góc $\\widehat{AMH}$ lớn hơn số đo góc $\\widehat{ANH}$',
        'Số đo góc $\\widehat{AMH}$ nhỏ hơn số đo góc $\\widehat{ANH}$'
    ]
    loigiai_vdc_1 = ('Vì $\\Delta AHM = \\Delta AHK$ nên $\\widehat{AMH} = \\widehat{AKH}$. Mà $\\widehat{AKH}$ là góc ngoài của $\\Delta AKN$ nên $\\widehat{AKH} = \\widehat{KAN} + \\widehat{ANH} > \\widehat{ANH}$, suy ra $\\widehat{AMH} > \\widehat{ANH}$.')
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
