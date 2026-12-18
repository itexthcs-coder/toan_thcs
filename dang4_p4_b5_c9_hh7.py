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

def bt_dang4_p4_b5_c9_hh7(self):
    k = random.randint(1, 4)
    ab = 6 * k
    ac = 8 * k
    bc = 10 * k
    r_val = 5 * k

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có điểm $O$ cách đều ba đỉnh $A, B, C$ và $O$ nằm trên cạnh $BC$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $O$ là trung điểm của cạnh $BC$ và chứng minh $\\Delta ABC$ là tam giác vuông tại $A$.
\\item Biết $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Hãy xác định trực tâm $H$ của $\\Delta ABC$ và tính độ dài các đoạn thẳng $OA, OH$.
\\end{enumEX}'''
        % (str(ab), str(ac), str(bc))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $O$ cách đều ba đỉnh $A, B, C$ nên $OA = OB = OC$. Vì $O$ nằm trên đoạn thẳng $BC$ và $OB = OC$ nên $O$ là trung điểm của cạnh $BC$.\\\\
Xét hai tam giác cân $\\Delta OAB$ (cân tại $O$) và $\\Delta OAC$ (cân tại $O$), ta có $\\widehat{OAB} = \\widehat{B}$ và $\\widehat{OAC} = \\widehat{C}$.\\\\
Vì tia $OA$ nằm giữa hai tia $AB, AC$ nên $\\widehat{BAC} = \\widehat{OAB} + \\widehat{OAC} = \\widehat{B} + \\widehat{C}$.\\\\
Tổng ba góc trong $\\Delta ABC$ là $\\widehat{BAC} + \\widehat{B} + \\widehat{C} = 180^\\circ \\Rightarrow 2\\widehat{BAC} = 180^\\circ \\Rightarrow \\widehat{BAC} = 90^\\circ$. Vậy $\\Delta ABC$ vuông tại $A$.
\\item Vì $\\Delta ABC$ vuông tại $A$ nên hai cạnh góc vuông $AB$ và $AC$ đồng thời là hai đường cao cắt nhau tại $A$, do đó trực tâm $H$ trùng với đỉnh $A$ ($H \\equiv A$).\\\\
Vì $O$ là trung điểm của $BC$ nên $OB = OC = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ cm}$.\\\\
Suy ra $OA = OB = %s\\text{ cm}$, và vì $H \\equiv A$ nên $OH = OA = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(bc), str(r_val), str(r_val), str(r_val))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
