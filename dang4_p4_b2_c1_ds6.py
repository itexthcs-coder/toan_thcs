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

def bt_dang4_p4_b2_c1_ds6(self):
    a, b = sorted(random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 2))
    all_nums = sorted([
        100 * a + 10 * b + 0,
        100 * a + 10 * 0 + b,
        100 * b + 10 * a + 0,
        100 * b + 10 * 0 + a,
    ])
    min_n = all_nums[0]
    max_n = all_nums[-1]
    tong = min_n + max_n
    hieu = max_n - min_n

    noidungcauhoi = (
        """Chỉ dùng ba chữ số $0; %s; %s$ (mỗi chữ số chỉ viết một lần trong mỗi số):
\\begin{enumEX}[a)]{1}
\\item Hãy viết tất cả các số tự nhiên có ba chữ số lập được từ ba chữ số trên.
\\item Biểu diễn số lớn nhất và số nhỏ nhất vừa lập được thành tổng giá trị các chữ số của chúng, rồi tính tổng và hiệu của hai số đó.
\\end{enumEX}"""
        % (str(a), str(b))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Vì chữ số hàng trăm phải khác $0$ nên chữ số hàng trăm chỉ có thể là $%s$ hoặc $%s$.\\\\
Tất cả các số tự nhiên có ba chữ số lập được (mỗi chữ số viết một lần) gồm $4$ số là: $%s$.
\\item Trong bốn số trên, số lớn nhất là $%s$ và số nhỏ nhất là $%s$.\\\\
Biểu diễn thành tổng giá trị các chữ số:\\\\
$%s = (%s \\cdot 100) + (%s \\cdot 10) + 0$;\\\\
$%s = (%s \\cdot 100) + (0 \\cdot 10) + %s = (%s \\cdot 100) + %s$.\\\\
Tổng của hai số là: $%s + %s = %s$.\\\\
Hiệu của hai số là: $%s - %s = %s$.
\\end{enumEX}"""
        % (str(a), str(b), ', '.join(str(v) for v in all_nums),
           str(max_n), str(min_n),
           str(max_n), str(b), str(a),
           str(min_n), str(a), str(b), str(a), str(b),
           str(max_n), str(min_n), fmt_int_space(tong),
           str(max_n), str(min_n), str(hieu))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
