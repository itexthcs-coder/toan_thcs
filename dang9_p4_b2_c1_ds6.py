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

def bt_dang9_p4_b2_c1_ds6(self):
    # A = 100a + B = k*B => 100a = (k-1)*B
    # Chọn k = 9 => 100a = 8B => 25a = 2B => a chẵn: a in {2, 4, 6}, B in {25, 50, 75} -> A in {225, 450, 675}
    # Hoặc k = 6 => 100a = 5B => B = 20a => a in {1, 2, 3, 4}, B in {20, 40, 60, 80} -> A in {120, 240, 360, 480}
    mode = random.choice([9, 6])
    if mode == 9:
        k = 9
        sols_desc = 'Vì $100a = 8B \\Rightarrow 25a = 2B$. Vì $25$ không chia hết cho $2$ nên $a$ phải chia hết cho $2$ (tức $a \\in \\{2; 4; 6; 8\\}$).\\\\Lần lượt thử các giá trị của $a$: với $a = 2 \\Rightarrow B = 25$; với $a = 4 \\Rightarrow B = 50$; với $a = 6 \\Rightarrow B = 75$; còn với $a = 8 \\Rightarrow B = 100$ (loại vì $B$ chỉ có $2$ chữ số).\\\\Vậy có $3$ số thỏa mãn là: $225; 450; 675$.'
    else:
        k = 6
        sols_desc = 'Vì $100a = 5B \\Rightarrow B = 20a$. Để $B$ là số có hai chữ số ($10 \\le B \\le 99$) thì $a \\in \\{1; 2; 3; 4\\}$ (nếu $a \\ge 5$ thì $B \\ge 100$, loại).\\\\Tương ứng với $a = 1; 2; 3; 4$, ta được $B = 20; 40; 60; 80$.\\\\Vậy có $4$ số thỏa mãn là: $120; 240; 360; 480$.'

    noidungcauhoi = (
        """Cho số tự nhiên $A = \\overline{abc}$ có ba chữ số ($a \\neq 0$). Khi xóa đi chữ số hàng trăm $a$, ta được số có hai chữ số là $B = \\overline{bc}$. Biết rằng $A$ gấp $%s$ lần số $B$.
\\begin{enumEX}[a)]{1}
\\item Viết đẳng thức biểu diễn mối liên hệ giữa $a$ và $B$.
\\item Tìm tất cả các số tự nhiên $A$ thỏa mãn điều kiện trên.
\\end{enumEX}"""
        % str(k)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ta biểu diễn $A = 100a + \\overline{bc} = 100a + B$.\\\\
Theo đề bài: $A = %sB \\Rightarrow 100a + B = %sB \\Rightarrow 100a = %sB$.
\\item %s
\\end{enumEX}"""
        % (str(k), str(k), str(k - 1), sols_desc)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
