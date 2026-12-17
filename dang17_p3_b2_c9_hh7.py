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

def bt_dang17_p3_b2_c9_hh7(self):
    # Dạng 17: Tính chi phí tối thiểu lắp ống xiên nguyên mét từ bờ sông đến nông trại
    h = random.choice([12, 15, 18, 22])
    cost_per_m = random.choice([2, 3, 4])
    am_min = h + 1
    total_cost = am_min * cost_per_m
    kq_str = str(total_cost)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.8,0);\n'
        '\\coordinate (R) at (4.2,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (M) at (2.8,0);\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(H) (A)--(M);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một nông trại $A$ cách bờ sông thẳng $d$ một khoảng $AH = %s\\text{ m}$ ($AH \\perp d$ tại $H$). Do vị trí $H$ có vách đá nên người ta phải đặt máy bơm tại một điểm $M$ trên bờ sông ($M \\neq H$) sao cho chiều dài đường ống $AM$ là một số nguyên mét. Biết chi phí lắp đặt mỗi mét ống là $%s$ triệu đồng, hỏi chi phí tối thiểu (tính theo triệu đồng) để lắp đường ống $AM$ là bao nhiêu? %s'
                     % (h, cost_per_m, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $M \\neq H$ nên $AM$ là đường xiên còn $AH$ là đường vuông góc kẻ từ $A$ đến $d$, suy ra $AM > AH = %s\\text{ m}$.\\\\\n'
               'Vì chiều dài ống $AM$ là số nguyên mét nên chiều dài nhỏ nhất có thể là $AM = %s\\text{ m}$.\\\\\n'
               'Chi phí tối thiểu để lắp đặt đoạn ống đó là $%s \\cdot %s = %s$ triệu đồng.'
               % (h, am_min, am_min, cost_per_m, total_cost))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
