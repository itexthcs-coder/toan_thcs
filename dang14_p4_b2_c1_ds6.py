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

def bt_dang14_p4_b2_c1_ds6(self):
    c = random.randint(1, 5)
    a = c + random.randint(2, 4)
    if a > 9:
        a = 9
    b = random.choice([v for v in range(1, 9) if v != a and v != c])
    S_ac = a + c
    D = 99 * (a - c)
    ans = 100 * a + 10 * b + c

    noidungcauhoi = (
        """Cho số tự nhiên có ba chữ số $\\overline{abc}$ với $a > c > 0$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh rằng hiệu $\\overline{abc} - \\overline{cba}$ luôn chia hết cho cả $9$ và $11$.
\\item Biết $\\overline{abc} - \\overline{cba} = %s$, chữ số hàng trăm và hàng đơn vị có tổng bằng $%s$, còn chữ số hàng chục bằng $%s$. Hãy tìm số $\\overline{abc}$.
\\end{enumEX}"""
        % (str(D), str(S_ac), str(b))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ta có:\\\\
$\\overline{abc} - \\overline{cba} = (100a + 10b + c) - (100c + 10b + a) = 99a - 99c = 99 \\cdot (a - c)$.\\\\
Vì $99 = 9 \\cdot 11$ nên $99 \\cdot (a - c)$ chia hết cho cả $9$ và $11$.
\\item Theo câu a), ta có:\\\\
$99 \\cdot (a - c) = %s \\Rightarrow a - c = %s : 99 = %s$.\\\\
Mà $a + c = %s$ nên:\\\\
$a = \\dfrac{%s + %s}{2} = %s$; $c = %s - %s = %s$.\\\\
Với chữ số hàng chục $b = %s$, số cần tìm là $\\overline{abc} = %s$.
\\end{enumEX}"""
        % (str(D), str(D), str(a - c),
           str(S_ac),
           str(S_ac), str(a - c), str(a), str(S_ac), str(a), str(c),
           str(b), str(ans))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
