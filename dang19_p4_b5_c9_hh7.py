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

def bt_dang19_p4_b5_c9_hh7(self):
    pairs = [(6, 9, 4), (6, 12, 3), (10, 20, 5), (12, 16, 9), (12, 18, 8)]
    m0, h0, d0 = random.choice(pairs)
    k = random.choice([1, 2])
    m = m0 * k
    h = h0 * k
    d = d0 * k
    bc = 2 * m
    s_abc = m * h
    s_hbc = m * d
    s_diff = m * (h - d)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (5.4,0);\n'
        '\\coordinate (I) at (2.7,0);\n'
        '\\coordinate (A) at (2.7,4.2);\n'
        '\\coordinate (J) at (3.9,2.33);\n'
        '\\coordinate (H) at (2.7,1.56);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(I);\n'
        '\\draw[line width=1pt, dashed] (B)--(H)--(C) (B)--(J);\n'
        '\\draw[line width=0.8pt] (I) rectangle ++(0.22,0.22);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[below] {$I$};\n'
        '\\fill (J) circle (1pt) node[above right] {$J$};\n'
        '\\fill (H) circle (1pt) node[left] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Khung vì kèo mặt tiền của một mái nhà có dạng $\\Delta ABC$ cân tại $A$ với thanh giằng đứng $AI \\perp BC$ ($I \\in BC$), hai thanh giằng phụ $BJ \\perp AC$ và $CK \\perp AB$ cắt $AI$ tại điểm $H$ (như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Giải thích vì sao $H$ là trực tâm của $\\Delta ABC$ và chứng minh $I$ là trung điểm của xà ngang $BC$, đồng thời $AI$ là đường trung trực của $BC$.
\\item Biết xà ngang $BC = %s\\text{ dm}$, chiều cao $AI = %s\\text{ dm}$ và khoảng cách $HI = %s\\text{ dm}$. Tính diện tích $\\Delta ABC$, diện tích $\\Delta HBC$ và tổng diện tích hai phần tam giác $\\Delta ABH, \\Delta ACH$.
\\end{enumEX}'''
        % (tikz_code, str(bc), str(h), str(d))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Trong $\\Delta ABC$, ba đoạn $AI, BJ, CK$ đều kẻ từ đỉnh vuông góc với cạnh đối diện nên là ba đường cao, do đó giao điểm $H$ là trực tâm của $\\Delta ABC$.\\\\
Vì $\\Delta ABC$ cân tại $A$ và $AI \\perp BC$ nên $\\Delta AIB = \\Delta AIC$ (cạnh huyền -- cạnh góc vuông), suy ra $IB = IC$ (nên $I$ là trung điểm $BC$) và $AI \\perp BC$ tại trung điểm $I$ nên $AI$ là đường trung trực của $BC$.
\\item Diện tích khung mái $\\Delta ABC$ là $S_{\\Delta ABC} = \\dfrac{1}{2} AI \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ dm}^2$.\\\\
Diện tích phần $\\Delta HBC$ là $S_{\\Delta HBC} = \\dfrac{1}{2} HI \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ dm}^2$.\\\\
Tổng diện tích hai phần $\\Delta ABH$ và $\\Delta ACH$ là $S_{\\Delta ABC} - S_{\\Delta HBC} = %s - %s = %s\\text{ dm}^2$.
\\end{enumEX}'''
        % (str(h), str(bc), str(s_abc), str(d), str(bc), str(s_hbc), str(s_abc), str(s_hbc), str(s_diff))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
