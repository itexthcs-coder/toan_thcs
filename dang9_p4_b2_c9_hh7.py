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

def bt_dang9_p4_b2_c9_hh7(self):
    ang_A = random.choice([105, 112, 120, 126])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.5,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (B) at (0,2.5);\n'
        '\\coordinate (K) at (-0.6,-1.75);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt, dashed] (H)--(A) (B)--(H) (A)--(K) (C)--(K);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[below right] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (H) circle (1pt) node[below left] {$H$};\n'
        '\\fill (K) circle (1pt) node[below left] {$K$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ có góc $\\widehat{BAC} = %s^{\\circ}$. Kẻ $BH \\perp AC$ tại $H$ ($H$ thuộc đường thẳng $AC$) và $CK \\perp AB$ tại $K$ ($K$ thuộc đường thẳng $AB$). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao $H$ nằm trên tia đối của tia $AC$ và $K$ nằm trên tia đối của tia $AB$.\n'
        '\\item Chứng minh $BH < AB < BC$ và $CK < AC < BC$, từ đó suy ra $BH + CK < AB + AC < 2BC$.\n'
        '\\end{enumEX}'
        % (ang_A, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $\\widehat{BAC} = %s^{\\circ} > 90^{\\circ}$ nên góc kề bù $\\widehat{BAH} = %s^{\\circ}$ là góc nhọn. Trong $\\Delta BHA$ vuông tại $H$, góc nhọn $\\widehat{BAH}$ nằm về phía tia đối của tia $AC$ nên $H$ nằm trên tia đối của tia $AC$.\\\\\n'
        'Tương tự, góc kề bù với $\\widehat{BAC}$ tại đỉnh $A$ là $\\widehat{CAK} = %s^{\\circ}$ là góc nhọn, nên chân đường vuông góc $K$ nằm trên tia đối của tia $AB$.\n'
        '\\item Trong $\\Delta BHA$ vuông tại $H$, $BH$ là đường vuông góc còn $AB$ là đường xiên nên $BH < AB$. Trong $\\Delta ABC$ có $\\widehat{BAC}$ là góc tù nên $BC$ là cạnh lớn nhất, suy ra $AB < BC$. Do đó $BH < AB < BC$ $(1)$.\\\\\n'
        'Tương tự, trong $\\Delta CKA$ vuông tại $K$ có $CK < AC$, kết hợp $AC < BC$ trong $\\Delta ABC$ tù tại $A$, ta có $CK < AC < BC$ $(2)$.\\\\\n'
        'Cộng vế theo vế $(1)$ và $(2)$ suy ra $BH + CK < AB + AC < 2BC$.\n'
        '\\end{enumEX}'
        % (ang_A, 180 - ang_A, 180 - ang_A)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
