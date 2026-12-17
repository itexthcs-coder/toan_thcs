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

def bt_dang16_p3_b2_c9_hh7(self):
    # Dạng 16: Tính thời gian chậm hơn khi bơi theo đường xiên OB so với đường vuông góc OA
    oa, ob, v = random.choice([
        (Decimal('15'), Decimal('18'), Decimal('1.5')),
        (Decimal('16'), Decimal('20'), Decimal('2')),
        (Decimal('18'), Decimal('24'), Decimal('1.5')),
        (Decimal('20'), Decimal('26'), Decimal('2')),
    ])
    t_diff = (ob - oa) / v
    kq_str = fmt_num(t_diff)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.6,2.2);\n'
        '\\coordinate (R) at (4.4,2.2);\n'
        '\\coordinate (A) at (0.6,2.2);\n'
        '\\coordinate (B) at (2.8,2.2);\n'
        '\\coordinate (O) at (0.6,0);\n'
        '\\draw[line width=1pt] (L)--(R) (-0.6,0)--(4.4,0) (O)--(A) (O)--(B);\n'
        '\\draw[line width=1pt] (0.6,1.95)--(0.85,1.95)--(0.85,2.2);\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một bể bơi hình chữ nhật có chiều rộng (khoảng cách vuông góc $OA$ từ điểm xuất phát $O$ tới bờ bên kia) là $%s\\text{ m}$. Bạn An xuất phát từ $O$ bơi sang bờ đối diện với vận tốc không đổi $%s\\text{ m/s}$ theo đường xiên $OB = %s\\text{ m}$. Hỏi bạn An bơi chậm hơn bao nhiêu giây so với khi bơi theo đường vuông góc $OA$? %s'
                     % (fmt_num(oa), fmt_num(v), fmt_num(ob), tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Thời gian bơi theo đường vuông góc ngắn nhất $OA$ là $\\dfrac{%s}{%s} = %s$ giây.\\\\\n'
               'Thời gian bơi theo đường xiên $OB$ là $\\dfrac{%s}{%s} = %s$ giây.\\\\\n'
               'Vậy bạn An bơi chậm hơn là $%s - %s = %s$ giây.'
               % (fmt_num(oa), fmt_num(v), fmt_num(oa / v), fmt_num(ob), fmt_num(v), fmt_num(ob / v),
                  fmt_num(ob / v), fmt_num(oa / v), kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
