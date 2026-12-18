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

def bt_dang1_p4_b5_c9_hh7(self):
    r_val = random.randint(4, 10)
    a = random.randint(3, 2 * r_val - 2)
    p_obc = 2 * r_val + a
    tot_o = 3 * r_val

    noidungcauhoi = (
        '''Cho $\\Delta ABC$, gọi $O$ là giao điểm các đường trung trực của hai cạnh $BC$ và $CA$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $OA = OB = OC$, từ đó suy ra điểm $O$ nằm trên đường trung trực của cạnh $AB$.
\\item Biết $OA = %s\\text{ cm}$ và độ dài cạnh $BC = %s\\text{ cm}$. Tính chu vi $\\Delta OBC$ và chứng minh chu vi $\\Delta ABC$ nhỏ hơn $%s\\text{ cm}$.
\\end{enumEX}'''
        % (str(r_val), str(a), str(2 * tot_o))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $O$ nằm trên đường trung trực của cạnh $BC$ nên $OB = OC$.\\\\
Vì $O$ nằm trên đường trung trực của cạnh $CA$ nên $OC = OA$.\\\\
Suy ra $OA = OB = OC$. Vì $OA = OB$ nên điểm $O$ cách đều hai đầu mút $A$ và $B$, tức là $O$ nằm trên đường trung trực của cạnh $AB$.
\\item Vì $OB = OC = OA = %s\\text{ cm}$ nên chu vi $\\Delta OBC$ là $OB + OC + BC = %s + %s + %s = %s\\text{ cm}$.\\\\
Áp dụng bất đẳng thức tam giác (hoặc tính chất đoạn thẳng nếu $O$ thuộc cạnh) cho các bộ ba điểm $(O, A, B)$, $(O, B, C)$, $(O, C, A)$, ta có: $AB \\le OA + OB$, $BC \\le OB + OC$, $CA \\le OC + OA$ (dấu bằng xảy ra ở tối đa một bất đẳng thức vì $A, B, C$ không thẳng hàng).\\\\
Cộng vế theo vế ta được: $AB + BC + CA < 2(OA + OB + OC) = 2 \\cdot 3 \\cdot %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(r_val), str(r_val), str(r_val), str(a), str(p_obc), str(r_val), str(2 * tot_o))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
