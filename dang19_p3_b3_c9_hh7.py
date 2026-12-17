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

def bt_dang19_p3_b3_c9_hh7(self):
    P = random.choice([28, 34, 42, 50])
    cost = random.choice([2, 3, 4])
    ad_max = P // 2 - 1
    total_cost = ad_max * cost
    kq_str = str(total_cost)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.7,2.5);\n'
        '\\coordinate (D) at (2.4,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một khu vườn hình $\\Delta ABC$ có chu vi hàng rào bằng $%s\\text{ m}$. Chủ vườn mở một lối đi thẳng từ cổng $A$ đến điểm $D$ nằm giữa hàng rào $BC$ sao cho độ dài $AD$ (theo $\\text{m}$) là số nguyên lớn nhất có thể. Biết chi phí lát sỏi cho mỗi mét lối đi là $%s$ trăm nghìn đồng, hỏi chủ vườn phải trả bao nhiêu trăm nghìn đồng để lát sỏi lối đi $AD$? %s'
                     % (P, cost, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Theo Bài 9.13 SGK, độ dài lối đi $AD < \\dfrac{AB + BC + CA}{2} = \\dfrac{%s}{2} = %s\\text{ m}$.\\\\\n'
               'Vì $AD$ là số nguyên lớn nhất nên $AD = %s\\text{ m}$.\\\\\n'
               'Chi phí lát sỏi cho lối đi $AD$ là $%s \\cdot %s = %s$ trăm nghìn đồng.'
               % (P, P // 2, ad_max, ad_max, cost, total_cost))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
