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

def bt_dang15_p4_b2_c1_ds6(self):
    a, b, c = sorted(random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 3))
    nums = sorted([100 * x + 10 * y + z for x in (a, b, c) for y in (a, b, c) for z in (a, b, c) if x != y and y != z and x != z])
    tong = sum(nums)
    s_abc = a + b + c

    noidungcauhoi = (
        """Cho ba chữ số khác $0$ và khác nhau là $%s; %s; %s$.
\\begin{enumEX}[a)]{1}
\\item Hãy viết tập hợp $S$ gồm tất cả các số tự nhiên có ba chữ số khác nhau được lập từ ba chữ số trên.
\\item Tính tổng tất cả các số trong tập hợp $S$ và chứng tỏ rằng tổng đó chia hết cho $222$.
\\end{enumEX}"""
        % (str(a), str(b), str(c))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Từ ba chữ số $%s, %s, %s$ lập được đúng $6$ số có ba chữ số khác nhau nên:\\\\
$S = \\{%s\\}$.
\\item Tổng tất cả $6$ số trong $S$ là:\\\\
$T = %s = %s$.\\\\
Ta thấy mỗi chữ số $%s, %s, %s$ xuất hiện đúng $2$ lần ở hàng trăm, $2$ lần ở hàng chục và $2$ lần ở hàng đơn vị, nên:\\\\
$T = 2 \\cdot 100 \\cdot (%s + %s + %s) + 2 \\cdot 10 \\cdot (%s + %s + %s) + 2 \\cdot (%s + %s + %s) = 222 \\cdot %s = %s$.\\\\
Do đó $T$ chia hết cho $222$.
\\end{enumEX}"""
        % (str(a), str(b), str(c),
           '; '.join(str(v) for v in nums),
           ' + '.join(str(v) for v in nums), fmt_int_space(tong),
           str(a), str(b), str(c),
           str(a), str(b), str(c), str(a), str(b), str(c), str(a), str(b), str(c), str(s_abc), fmt_int_space(tong))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
