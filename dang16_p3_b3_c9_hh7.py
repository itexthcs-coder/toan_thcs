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

def bt_dang16_p3_b3_c9_hh7(self):
    ab = random.choice([Decimal('3.6'), Decimal('4.2'), Decimal('5.4'), Decimal('6.3')])
    c_min = int(ab) + 1
    extra = Decimal(c_min) - ab
    kq_str = fmt_num(extra)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.6,0);\n'
        '\\coordinate (R) at (4.6,0);\n'
        '\\coordinate (A) at (0.6,2.0);\n'
        '\\coordinate (B) at (3.8,-1.2);\n'
        '\\coordinate (C) at (2.6,0);\n'
        '\\coordinate (C1) at (0.8,0);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(B);\n'
        '\\draw[line width=1pt, dashed] (A)--(C1)--(B);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (C1) circle (1pt) node[below left] {$C\'$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một trạm biến áp $A$ và khu dân cư $B$ ở hai bên bờ sông có khoảng cách đường thẳng $AB = %s\\text{ km}$ (cắt bờ sông $d$ tại điểm $C$). Nếu dựng cột điện ở vị trí $C\' \\in d$ không thẳng hàng với $A, B$ thì tổng chiều dài dây dẫn $C\'A + C\'B$ (tính theo $\\text{km}$) phải là một số nguyên. Hỏi phương án dựng tại $C\'$ tốn thêm tối thiểu bao nhiêu $\\text{km}$ dây so với phương án dựng tại $C$? %s'
                     % (fmt_num(ab), tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Nếu dựng cột tại $C$ nằm trên đoạn $AB$ thì tổng dây dẫn là $CA + CB = AB = %s\\text{ km}$.\\\\\n'
               'Nếu dựng tại $C\'$ không thẳng hàng với $A, B$ thì trong $\\Delta AC\'B$ ta có $C\'A + C\'B > AB = %s\\text{ km}$.\\\\\n'
               'Vì $C\'A + C\'B$ là số nguyên $\\text{km}$ nên giá trị nhỏ nhất là $%s\\text{ km}$.\\\\\n'
               'Phần dây tốn thêm tối thiểu là $%s - %s = %s\\text{ km}$.'
               % (fmt_num(ab), fmt_num(ab), c_min, c_min, fmt_num(ab), kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
