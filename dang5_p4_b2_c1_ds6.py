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

def bt_dang5_p4_b2_c1_ds6(self):
    b = random.randint(1, 5)
    a = b + random.randint(2, 4)
    if a > 9:
        a = 9
    ab_val = 10 * a + b
    ba_val = 10 * b + a
    S = ab_val + ba_val
    D = ab_val - ba_val

    noidungcauhoi = (
        """Cho số tự nhiên có hai chữ số $\\overline{ab}$ (với $a > b > 0$) và số $\\overline{ba}$ thu được bằng cách đổi chỗ hai chữ số đó.
\\begin{enumEX}[a)]{1}
\\item Chứng minh rằng tổng $\\overline{ab} + \\overline{ba}$ luôn chia hết cho $11$ và hiệu $\\overline{ab} - \\overline{ba}$ luôn chia hết cho $9$.
\\item Áp dụng: Tìm số $\\overline{ab}$ biết $\\overline{ab} + \\overline{ba} = %s$ và $\\overline{ab} - \\overline{ba} = %s$.
\\end{enumEX}"""
        % (str(S), str(D))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Biểu diễn theo cấu tạo thập phân: $\\overline{ab} = 10a + b$ và $\\overline{ba} = 10b + a$.\\\\
Ta có:\\\\
$\\overline{ab} + \\overline{ba} = (10a + b) + (10b + a) = 11a + 11b = 11 \\cdot (a + b)$, luôn chia hết cho $11$.\\\\
$\\overline{ab} - \\overline{ba} = (10a + b) - (10b + a) = 9a - 9b = 9 \\cdot (a - b)$, luôn chia hết cho $9$.
\\item Áp dụng kết quả câu a), ta có:\\\\
$11 \\cdot (a + b) = %s \\Rightarrow a + b = %s : 11 = %s$;\\\\
$9 \\cdot (a - b) = %s \\Rightarrow a - b = %s : 9 = %s$.\\\\
Từ tổng và hiệu của $a$ và $b$, ta tìm được:\\\\
$a = \\dfrac{%s + %s}{2} = %s$; $b = %s - %s = %s$.\\\\
Vậy số cần tìm là $\\overline{ab} = %s$.
\\end{enumEX}"""
        % (str(S), str(S), str(a + b),
           str(D), str(D), str(a - b),
           str(a + b), str(a - b), str(a), str(a + b), str(a), str(b),
           str(ab_val))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
