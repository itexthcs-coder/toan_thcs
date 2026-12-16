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

def bt_dang20_p4_b1_c9_hh7(self):
    alpha = random.choice([56, 60, 64, 68])
    beta = random.choice([34, 38, 42])
    abc = 90 - alpha
    bcd = 180 - alpha
    cbd = alpha - beta
    h = random.choice([6, 8, 9, 10])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (C) at (2.2,0);\n'
        '\\coordinate (D) at (5.0,0);\n'
        '\\coordinate (B) at (0,3.2);\n'
        '\\draw[line width=1pt] (A)--(D) (A)--(B) (B)--(C) (B)--(D);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một cột đèn cao $AB = %s\\text{ m}$ dựng thẳng đứng vuông góc với mặt đất tại $A$. Người ta neo hai sợi dây cáp từ đỉnh $B$ xuống hai cọc $C, D$ trên mặt đất sao cho $A, C, D$ thẳng hàng ($C$ nằm giữa $A$ và $D$). Biết $\\widehat{BCA} = %s^{\\circ}$ và $\\widehat{BDA} = %s^{\\circ}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo các góc $\\widehat{ABC}, \\widehat{BCD}$ và $\\widehat{CBD}$.\n'
        '\\item Chứng minh $AB < BC < BD$. Nếu chỉ có một sợi dây cáp dài đúng $%s\\text{ m}$ thì có thể căng thẳng từ đỉnh $B$ đến cọc $C$ được không? Vì sao?\n'
        '\\end{enumEX}'
        % (h, alpha, beta, tikz, h)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $\\Delta ABC$ vuông tại $A$, ta có $\\widehat{ABC} = 90^{\\circ} - \\widehat{BCA} = 90^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\\n'
        'Vì $C$ nằm giữa $A$ và $D$ nên $\\widehat{BCA}$ và $\\widehat{BCD}$ kề bù, suy ra $\\widehat{BCD} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\\n'
        'Xét $\\Delta BCD$, ta có $\\widehat{CBD} = 180^{\\circ} - (\\widehat{BCD} + \\widehat{D}) = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\n'
        '\\item Trong $\\Delta ABC$ vuông tại $A$, cạnh huyền $BC$ là cạnh lớn nhất nên $AB < BC$ $(1)$.\\\\\n'
        'Trong $\\Delta BCD$ có $\\widehat{BCD} = %s^{\\circ} > 90^{\\circ}$ là góc tù, nên cạnh $BD$ đối diện với $\\widehat{BCD}$ là cạnh lớn nhất, suy ra $BC < BD$ $(2)$.\\\\\n'
        'Từ $(1)$ và $(2)$ suy ra $AB < BC < BD$.\\\\\n'
        'Vì $BC > AB = %s\\text{ m}$ nên sợi dây cáp dài $%s\\text{ m}$ ngắn hơn khoảng cách từ $B$ đến $C$, do đó không thể căng thẳng từ đỉnh $B$ đến cọc $C$.\n'
        '\\end{enumEX}'
        % (alpha, abc, alpha, bcd, bcd, beta, cbd, bcd, h, h)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
