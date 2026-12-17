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

def bt_dang3_p4_b2_c9_hh7(self):
    a = random.choice([4, 5, 6, 7])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.8);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (2.8,0);\n'
        '\\coordinate (D) at (2.8,2.8);\n'
        '\\coordinate (M) at (1.5,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(M) (A)--(C);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above right] {$D$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình vuông $ABCD$ có độ dài cạnh bằng $%s\\text{ cm}$. Lấy điểm $M$ tùy ý nằm trên các cạnh của hình vuông. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong bốn đỉnh của hình vuông $ABCD$, tìm những đỉnh cách đều hai điểm $A, C$ và tìm đỉnh (khác $A$) cách đều hai đường thẳng $AB, AD$. Giải thích.\n'
        '\\item Chứng minh rằng với mọi vị trí của $M$ trên các cạnh của hình vuông, ta luôn có $AM \\le AC$. Hỏi tại vị trí nào của $M$ thì $AM$ lớn nhất?\n'
        '\\end{enumEX}'
        % (a, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $ABCD$ là hình vuông cạnh $%s\\text{ cm}$ nên $BA = BC = %s\\text{ cm}$ và $DA = DC = %s\\text{ cm}$. Vậy hai đỉnh $B$ và $D$ cách đều hai điểm $A$ và $C$.\\\\\n'
        'Xét khoảng cách đến hai đường thẳng $AB$ và $AD$: đỉnh $C$ có $CB \\perp AB$ và $CD \\perp AD$ với $CB = CD = %s\\text{ cm}$ nên $C$ cách đều hai đường thẳng $AB, AD$ (còn $B \\in AB$ và $D \\in AD$ nên mỗi điểm có một khoảng cách bằng $0$ và một khoảng cách bằng $%s\\text{ cm}$).\n'
        '\\item Xét bốn cạnh của hình vuông $ABCD$ (trong $\\Delta ABC$ vuông tại $B$ ta có $AB < AC$ và $AD = BC < AC$):\\\\\n'
        '- Nếu $M$ nằm trên cạnh $AB$ hoặc cạnh $AD$ thì $AM \\le %s\\text{ cm} < AC$.\\\\\n'
        '- Nếu $M$ nằm trên cạnh $BC$ ($M \\neq C$): nếu $M \\equiv B$ thì $AM = AB < AC$; nếu $M$ nằm giữa $B$ và $C$ thì $\\widehat{AMB}$ nhọn $\\Rightarrow \\widehat{AMC}$ tù $\\Rightarrow AM < AC$.\\\\\n'
        '- Tương tự, nếu $M$ nằm trên cạnh $CD$ ($M \\neq C$) thì $AM < AC$.\\\\\n'
        '- Nếu $M \\equiv C$ thì $AM = AC$.\\\\\n'
        'Vậy với mọi $M$ trên các cạnh hình vuông, $AM \\le AC$ và $AM$ lớn nhất khi $M$ trùng với đỉnh $C$.\n'
        '\\end{enumEX}'
        % (a, a, a, a, a, a)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
