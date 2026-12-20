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

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

ROMAN_30 = {
    1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
    6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X',
    11: 'XI', 12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'XV',
    16: 'XVI', 17: 'XVII', 18: 'XVIII', 19: 'XIX', 20: 'XX',
    21: 'XXI', 22: 'XXII', 23: 'XXIII', 24: 'XXIV', 25: 'XXV',
    26: 'XXVI', 27: 'XXVII', 28: 'XXVIII', 29: 'XXIX', 30: 'XXX',
}

def bt_dang8_p4_b2_c1_ds6(self):
    A = random.randint(14, 85)
    k = random.randint(1, 9)
    B = k * 100 + A
    C = A * 10 + k
    T = B + C

    noidungcauhoi = (
        """Cho một số tự nhiên có hai chữ số là $A = \\overline{ab}$. Nếu viết thêm chữ số $%s$ vào bên trái số $A$ ta được số $B$; nếu viết thêm chữ số $%s$ vào bên phải số $A$ ta được số $C$.
\\begin{enumEX}[a)]{1}
\\item Biểu diễn mỗi số $B$ và $C$ theo $A$.
\\item Biết tổng $B + C = %s$, hãy tìm số tự nhiên $A$.
\\end{enumEX}"""
        % (str(k), str(k), fmt_int_space(T))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Biểu diễn $B$ và $C$ theo $A$:
\\begin{itemize}
\\item Khi viết thêm chữ số $%s$ vào bên trái số có $2$ chữ số $A$, chữ số $%s$ đứng ở hàng trăm nên $B = %s + A$.
\\item Khi viết thêm chữ số $%s$ vào bên phải số $A$, ta được $C = 10 \\cdot A + %s$.
\\end{itemize}
\\item Theo đề bài, ta có $B + C = %s$, suy ra:\\\\
$(%s + A) + (10A + %s) = %s \\Rightarrow 11A + %s = %s$.\\\\
$11A = %s - %s = %s \\Rightarrow A = %s : 11 = %s$.\\\\
Vậy số tự nhiên có hai chữ số cần tìm là $A = %s$.
\\end{enumEX}"""
        % (str(k), str(k), str(k * 100),
           str(k), str(k),
           fmt_int_space(T),
           str(k * 100), str(k), fmt_int_space(T), str(k * 100 + k), fmt_int_space(T),
           fmt_int_space(T), str(k * 100 + k), str(11 * A), str(11 * A), str(A), str(A))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
