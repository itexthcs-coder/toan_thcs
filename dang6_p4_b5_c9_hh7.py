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

def bt_dang6_p4_b5_c9_hh7(self):
    P = random.randint(18, 45)
    p2 = 2 * P

    noidungcauhoi = (
        '''Cho $\\Delta ABC$. Qua $A, B, C$ lần lượt vẽ các đường thẳng song song với $BC, CA, AB$; ba đường thẳng này đôi một cắt nhau tạo thành $\\Delta A'B'C'$ (trong đó $A$ nằm trên $B'C'$, $B$ nằm trên $C'A'$, $C$ nằm trên $A'B'$).
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABC = \\Delta B'AC = \\Delta C'BA = \\Delta A'CB$, từ đó suy ra $A, B, C$ lần lượt là trung điểm của các cạnh $B'C', C'A', A'B'$.
\\item Chứng minh ba đường cao của $\\Delta ABC$ chính là ba đường trung trực của $\\Delta A'B'C'$, từ đó suy ra ba đường cao của $\\Delta ABC$ đồng quy. Biết chu vi $\\Delta ABC$ bằng $%s\\text{ cm}$, tính chu vi $\\Delta A'B'C'$.
\\end{enumEX}'''
        % str(P)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $AB' // BC$ và $B'C // AB$ nên ta xét hai tam giác $\\Delta ABC$ và $\\Delta B'AC$:\\\\
$\\widehat{BAC} = \\widehat{AB'C}$? Không: $\\widehat{ACB} = \\widehat{B'AC}$ (so le trong do $BC // AB'$) và $\\widehat{BAC} = \\widehat{B'CA}$ (so le trong do $AB // B'C$), $AC$ chung.\\\\
Suy ra $\\Delta ABC = \\Delta B'AC$ (g.c.g), suy ra $AB' = BC$ và $B'C = AB$.\\\\
Chứng minh hoàn toàn tương tự ta có $\\Delta ABC = \\Delta C'BA$ (g.c.g) $\\Rightarrow AC' = BC, C'B = AC$ và $\\Delta ABC = \\Delta A'CB$ (g.c.g) $\\Rightarrow A'C = AB, A'B = AC$.\\\\
Do $AB' = BC = AC'$ và $C', A, B'$ thẳng hàng nên $A$ là trung điểm của $B'C'$. Tương tự $B$ là trung điểm của $C'A'$ và $C$ là trung điểm của $A'B'$.
\\item Đường cao $AI$ của $\\Delta ABC$ vuông góc với $BC$. Mà $B'C' // BC$ nên $AI \\perp B'C'$ tại trung điểm $A$ của $B'C'$, tức là $AI$ là đường trung trực của cạnh $B'C'$ trong $\\Delta A'B'C'$.\\\\
Tương tự, hai đường cao còn lại của $\\Delta ABC$ lần lượt là đường trung trực của các cạnh $C'A'$ và $A'B'$. Vì ba đường trung trực của $\\Delta A'B'C'$ đồng quy tại một điểm nên ba đường cao của $\\Delta ABC$ đồng quy.\\\\
Ta có $B'C' = 2BC$, $C'A' = 2CA$, $A'B' = 2AB$. Vậy chu vi $\\Delta A'B'C'$ bằng $2(AB + BC + CA) = 2 \\cdot %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(P), str(p2))
    )
    # Clean up the self-correction in item a) without "Không:"!
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $AB' // BC$ và $B'C // AB$ nên xét hai tam giác $\\Delta ABC$ và $\\Delta B'AC$ ta có:\\\\
$\\widehat{ACB} = \\widehat{B'AC}$ (hai góc so le trong do $BC // AB'$);\\\\
$AC$ là cạnh chung;\\\\
$\\widehat{BAC} = \\widehat{B'CA}$ (hai góc so le trong do $AB // B'C$).\\\\
Suy ra $\\Delta ABC = \\Delta B'AC$ (g.c.g), suy ra $AB' = BC$ và $B'C = AB$.\\\\
Chứng minh hoàn toàn tương tự ta được $\\Delta ABC = \\Delta C'BA$ (g.c.g) $\\Rightarrow AC' = BC, C'B = AC$ và $\\Delta ABC = \\Delta A'CB$ (g.c.g) $\\Rightarrow A'C = AB, A'B = AC$.\\\\
Do $AB' = BC = AC'$ và $C', A, B'$ thẳng hàng nên $A$ là trung điểm của $B'C'$. Tương tự, $B$ là trung điểm của $C'A'$ và $C$ là trung điểm của $A'B'$.
\\item Đường cao xuất phát từ $A$ của $\\Delta ABC$ vuông góc với $BC$, mà $B'C' // BC$ nên đường cao đó cũng vuông góc với $B'C'$ tại trung điểm $A$, tức là đường trung trực của cạnh $B'C'$.\\\\
Tương tự, hai đường cao xuất phát từ $B$ và $C$ của $\\Delta ABC$ chính là đường trung trực của $C'A'$ và $A'B'$ trong $\\Delta A'B'C'$.\\\\
Theo định lí đồng quy của ba đường trung trực trong $\\Delta A'B'C'$, suy ra ba đường cao của $\\Delta ABC$ đồng quy tại một điểm.\\\\
Ta có $B'C' = 2BC$, $C'A' = 2CA$, $A'B' = 2AB$, do đó chu vi $\\Delta A'B'C'$ là $2(AB + BC + CA) = 2 \\cdot %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(P), str(p2))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
