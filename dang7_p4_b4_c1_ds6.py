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

def bt_dang7_p4_b4_c1_ds6(self):
    n_pairs = random.choice([10, 12, 15, 20])
    top = 2 * n_pairs
    # A = top - (top-1) + (top-2) - (top-3) + ... + 2 - 1 = n_pairs
    b_start = random.randint(21, 45)
    if b_start % 2 == 0:
        b_start += 1
    k = random.randint(8, 14)
    # Sum1 = (b_start+1) + (b_start+3) + ... + (b_start + 2k - 1)
    # Sum2 = b_start + (b_start+2) + ... + (b_start + 2k - 2)
    s1_first, s1_last = b_start + 1, b_start + 2 * k - 1
    s2_first, s2_last = b_start, b_start + 2 * k - 2

    noidungcauhoi = (
        """Tính giá trị các biểu thức sau một cách hợp lí:
\\begin{enumEX}[a)]{1}
\\item $A = %s - %s + %s - %s + \\dots + 2 - 1$;
\\item $B = (%s + %s + \\dots + %s) - (%s + %s + \\dots + %s)$ (mỗi ngoặc gồm $%s$ số hạng).
\\end{enumEX}"""
        % (top, top - 1, top - 2, top - 3, s1_first, s1_first + 2, s1_last, s2_first, s2_first + 2, s2_last, k)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Tổng số số hạng của $A$ là $%s$ số. Nhóm hai số liên tiếp thành một cặp:\\\\
$A = (%s - %s) + (%s - %s) + \\dots + (2 - 1)$ (gồm $%s : 2 = %s$ cặp).\\\\
Vì mỗi cặp đều có giá trị bằng $1$ nên $A = 1 \\cdot %s = %s$.
\\item Phá ngoặc và ghép từng cặp số hạng tương ứng ở hai nhóm:\\\\
$B = (%s - %s) + (%s - %s) + \\dots + (%s - %s)$.\\\\
Có $%s$ cặp, mỗi cặp có hiệu bằng $1$ nên $B = 1 \\cdot %s = %s$.
\\end{enumEX}"""
        % (
            top, top, top - 1, top - 2, top - 3, top, n_pairs, n_pairs, n_pairs,
            s1_first, s2_first, s1_first + 2, s2_first + 2, s1_last, s2_last, k, k, k,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
