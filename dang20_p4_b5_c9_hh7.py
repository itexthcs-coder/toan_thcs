# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang20_p4_b5_c9_hh7(self):
    tuples = [
        (10, 5, 15, 7.5),
        (12, 9, 8, 6.0),
        (12, 6, 15, 7.5),
        (15, 10, 12, 8.0),
        (16, 12, 20, 15.0),
        (20, 12, 15, 9.0),
        (20, 15, 24, 18.0)
    ]
    b, ha, a, hb = random.choice(tuples)
    s_abc = (a * ha) / 2.0
    s_s = fmt_num(s_abc)
    hb_s = fmt_num(hb)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (6,0);\n'
        '\\coordinate (A) at (2.1,3.6);\n'
        '\\coordinate (I) at (2.1,0);\n'
        '\\coordinate (J) at (3.94,1.9);\n'
        '\\coordinate (H) at (2.1,1.98);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(I) (B)--(J);\n'
        '\\draw[line width=0.8pt] (I) rectangle ++(0.22,0.22);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[below] {$I$};\n'
        '\\fill (J) circle (1pt) node[above right] {$J$};\n'
        '\\fill (H) circle (1pt) node[above left] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Một thửa ruộng hình tam giác $ABC$ có hai con mương thoát nước thẳng $AI \\perp BC$ và $BJ \\perp AC$ ($I \\in BC, J \\in AC$) cắt nhau tại điểm $H$ (như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Điểm $H$ đóng vai trò gì trong $\\Delta ABC$? Hãy giải thích vì sao đường thẳng nối từ đỉnh $C$ qua $H$ sẽ vuông góc với bờ rào $AB$.
\\item Biết bờ rào $BC = %s\\text{ m}$, bờ rào $AC = %s\\text{ m}$ và con mương $AI = %s\\text{ m}$. Tính diện tích thửa ruộng $\\Delta ABC$ và chiều dài con mương $BJ$.
\\end{enumEX}'''
        % (tikz_code, str(a), str(b), str(ha))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $AI \\perp BC$ và $BJ \\perp AC$ nên $AI, BJ$ là hai đường cao của $\\Delta ABC$, suy ra giao điểm $H$ của chúng là trực tâm của $\\Delta ABC$.\\\\
Do ba đường cao đồng quy tại trực tâm $H$ nên đường thẳng đi qua $C$ và $H$ là đường cao thứ ba, tức là $CH \\perp AB$.
\\item Diện tích thửa ruộng $\\Delta ABC$ là $S_{\\Delta ABC} = \\dfrac{1}{2} AI \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ m}^2$.\\\\
Mặt khác, $S_{\\Delta ABC} = \\dfrac{1}{2} BJ \\cdot AC \\Rightarrow %s = \\dfrac{1}{2} \\cdot BJ \\cdot %s$.\\\\
Vậy chiều dài con mương $BJ = \\dfrac{2 \\cdot %s}{%s} = %s\\text{ m}$.
\\end{enumEX}'''
        % (str(ha), str(a), s_s, s_s, str(b), s_s, str(b), hb_s)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
