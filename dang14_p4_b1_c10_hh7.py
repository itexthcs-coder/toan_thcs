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

def bt_dang14_p4_b1_c10_hh7(self):
    c = random.randint(2, 5)
    b = random.randint(c + 1, c + 3)
    a = random.randint(b + 1, b + 3)
    s1 = a * b
    s2 = b * c
    s3 = c * a
    V = a * b * c

    noidungcauhoi = (
        '''Cho một hình hộp chữ nhật có ba kích thước $a > b > c\\text{ (cm)}$, biết diện tích ba mặt có kích thước khác nhau lần lượt là $ab = %s\\text{ cm}^2$, $bc = %s\\text{ cm}^2$ và $ca = %s\\text{ cm}^2$.
\\begin{enumEX}[a)]{1}
\\item Tính thể tích của hình hộp chữ nhật đó.
\\item Tìm độ dài từng kích thước $a, b, c$ của hình hộp chữ nhật.
\\end{enumEX}'''
        % (str(s1), str(s2), str(s3))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Nhân vế theo vế ba đẳng thức $ab = %s$, $bc = %s$, $ca = %s$, ta được:\\\\
$(abc)^2 = V^2 = %s \\cdot %s \\cdot %s = %s$.\\\\
Vì $V > 0$ và $%s^2 = %s$ nên thể tích của hình hộp chữ nhật là $V = %s\\text{ cm}^3$.
\\item Từ $V = abc = %s\\text{ cm}^3$, ta tìm được từng kích thước:
\\begin{itemize}
\\item $a = \\dfrac{abc}{bc} = \\dfrac{%s}{%s} = %s\\text{ cm}$.
\\item $b = \\dfrac{abc}{ca} = \\dfrac{%s}{%s} = %s\\text{ cm}$.
\\item $c = \\dfrac{abc}{ab} = \\dfrac{%s}{%s} = %s\\text{ cm}$.
\\end{itemize}
\\end{enumEX}'''
        % (str(s1), str(s2), str(s3), str(s1), str(s2), str(s3), str(V * V), str(V), str(V * V), str(V), str(V), str(V), str(s2), str(a), str(V), str(s3), str(b), str(V), str(s1), str(c))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
