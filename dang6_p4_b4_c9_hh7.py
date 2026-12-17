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

def bt_dang6_p4_b4_c9_hh7(self):
    a = random.randint(5, 9)
    b = random.randint(2, a - 1)
    m1 = 3 * a
    m2 = 3 * b
    diff_g = 2 * a - 2 * b

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có hai đường trung tuyến $BM$ và $CN$ cắt nhau tại trọng tâm $G$, biết $\\widehat{GBC} > \\widehat{GCB}$.
\\begin{enumEX}[a)]{1}
\\item Hãy so sánh độ dài hai đoạn thẳng $GC$ và $GB$, từ đó so sánh độ dài hai đường trung tuyến $CN$ và $BM$.
\\item Biết độ dài hai đường trung tuyến $BM, CN$ gồm một đường dài $%s\\text{ cm}$ và một đường dài $%s\\text{ cm}$. Hãy xác định độ dài của mỗi đường trung tuyến $BM, CN$ và tính hiệu $GC - GB$.
\\end{enumEX}'''
        % (str(m1), str(m2))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta GBC$, đối diện với hai góc $\\widehat{GBC}$ và $\\widehat{GCB}$ lần lượt là hai cạnh $GC$ và $GB$.\\\\
Theo định lí về quan hệ giữa góc và cạnh đối diện trong một tam giác, từ $\\widehat{GBC} > \\widehat{GCB}$ suy ra $GC > GB$.\\\\
Vì $G$ là trọng tâm của $\\Delta ABC$ nên $GC = \\dfrac{2}{3}CN$ và $GB = \\dfrac{2}{3}BM$.\\\\
Do $GC > GB$ nên $\\dfrac{2}{3}CN > \\dfrac{2}{3}BM \\Rightarrow CN > BM$.
\\item Vì $CN > BM$ nên $CN = %s\\text{ cm}$ và $BM = %s\\text{ cm}$.\\\\
Khi đó $GC = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$ và $GB = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$.\\\\
Vậy hiệu $GC - GB = %s - %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(m1), str(m2), str(m1), str(2 * a), str(m2), str(2 * b), str(2 * a), str(2 * b), str(diff_g))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
