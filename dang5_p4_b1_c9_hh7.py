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

def bt_dang5_p4_b1_c9_hh7(self):
    ab, ac = random.choice([(5, 8), (6, 9), (4, 7), (7, 11)])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,3.2);\n'
        '\\coordinate (B) at (-2,0);\n'
        '\\coordinate (C) at (3.5,0);\n'
        '\\coordinate (M) at (0.75,0);\n'
        '\\coordinate (D) at (1.5,-3.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[left] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ có $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$. Gọi $M$ là trung điểm của cạnh $BC$. Trên tia đối của tia $MA$ lấy điểm $D$ sao cho $MD = MA$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $\\Delta ABM = \\Delta DCM$, từ đó tính độ dài đoạn thẳng $CD$.\n'
        '\\item Hãy so sánh hai góc $\\widehat{MAB}$ và $\\widehat{MAC}$.\n'
        '\\end{enumEX}'
        % (ab, ac, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xét $\\Delta ABM$ và $\\Delta DCM$, ta có:\\\\\n'
        '$MB = MC$ (vì $M$ là trung điểm của $BC$);\\\\\n'
        '$\\widehat{AMB} = \\widehat{DMC}$ (hai góc đối đỉnh);\\\\\n'
        '$MA = MD$ (theo giả thiết).\\\\\n'
        'Suy ra $\\Delta ABM = \\Delta DCM$ (c.g.c).\\\\\n'
        'Do đó $CD = AB = %s\\text{ cm}$ (hai cạnh tương ứng).\n'
        '\\item Vì $\\Delta ABM = \\Delta DCM$ nên $\\widehat{MAB} = \\widehat{MDC}$ (hai góc tương ứng), hay $\\widehat{MAB} = \\widehat{ADC}$.\\\\\n'
        'Xét $\\Delta ACD$, ta có $CD = %s\\text{ cm} < %s\\text{ cm} = AC$.\\\\\n'
        'Theo định lí quan hệ giữa góc và cạnh đối diện trong $\\Delta ACD$, góc đối diện với cạnh $CD$ nhỏ hơn góc đối diện với cạnh $AC$, tức là $\\widehat{CAD} < \\widehat{ADC}$.\\\\\n'
        'Mà $\\widehat{CAD}$ chính là $\\widehat{MAC}$ và $\\widehat{ADC} = \\widehat{MAB}$, suy ra $\\widehat{MAC} < \\widehat{MAB}$.\n'
        '\\end{enumEX}'
        % (ab, ab, ac)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
