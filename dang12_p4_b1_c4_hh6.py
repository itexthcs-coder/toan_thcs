# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang12_p4_b1_c4_hh6(self):
    a = random.randint(3, 10)
    cv_ngoai = 9 * a
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-0.7,1.212);\n'
        '\\coordinate (B) at (0.7,1.212);\n'
        '\\coordinate (C) at (1.4,0);\n'
        '\\coordinate (D) at (0.7,-1.212);\n'
        '\\coordinate (E) at (-0.7,-1.212);\n'
        '\\coordinate (F) at (-1.4,0);\n'
        '\\coordinate (M) at (2.612,-0.7);\n'
        '\\coordinate (N) at (1.912,-1.912);\n'
        '\\coordinate (P) at (0.7,-2.612);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt] (C)--(M)--(N)--(D);\n'
        '\\draw[line width=1pt] (D)--(P)--(N);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above left=1pt] {$D$};\n'
        '\\fill (E) circle (1pt) node[below left] {$E$};\n'
        '\\fill (F) circle (1pt) node[left] {$F$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình lục giác đều $ABCDEF$ cạnh $%s\\text{ cm}$. Bên ngoài lục giác đều, trên cạnh $CD$ dựng hình vuông $CDNM$ và trên cạnh $DN$ dựng tam giác đều $DNP$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo góc $\\widehat{BCM}$ và góc $\\widehat{EDN}$.\n'
        '\\item Tính số đo góc $\\widehat{EDP}$, từ đó cho biết góc $\\widehat{EDP}$ là góc gì.\n'
        '\\item Tính chu vi đường viền bên ngoài cùng của toàn bộ hình ghép $ABCMNPDEF$.\n'
        '\\end{enumEX}' % (a, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $ABCDEF$ là hình lục giác đều nên $\\widehat{BCD} = \\widehat{CDE} = 120^\\circ$.\\\\\n'
        'Vì $CDNM$ là hình vuông nên $\\widehat{DCM} = \\widehat{CDN} = 90^\\circ$.\\\\\n'
        'Tại đỉnh $C$: $\\widehat{BCM} = 360^\\circ - \\widehat{BCD} - \\widehat{DCM} = 360^\\circ - 120^\\circ - 90^\\circ = 150^\\circ$.\\\\\n'
        'Tại đỉnh $D$: $\\widehat{EDN} = 360^\\circ - \\widehat{CDE} - \\widehat{CDN} = 360^\\circ - 120^\\circ - 90^\\circ = 150^\\circ$.\n'
        '\\item Vì $DNP$ là tam giác đều nằm giữa hai tia $DE$ và $DN$ nên $\\widehat{NDP} = 60^\\circ$.\\\\\n'
        'Do đó $\\widehat{EDP} = \\widehat{EDN} - \\widehat{NDP} = 150^\\circ - 60^\\circ = 90^\\circ$.\\\\\n'
        'Vậy $\\widehat{EDP}$ là góc vuông.\n'
        '\\item Tất cả các cạnh trên đường viền ngoài cùng đều có độ dài bằng $%s\\text{ cm}$, gồm $9$ cạnh là $AB, BC, CM, MN, NP, PD, DE, EF, FA$.\\\\\n'
        'Chu vi hình ghép là: $9 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (a, a, cv_ngoai)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
