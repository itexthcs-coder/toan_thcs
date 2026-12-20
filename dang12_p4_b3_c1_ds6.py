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
def bt_dang12_p4_b3_c1_ds6(self):
    u1 = random.randint(1, 5)
    t2 = random.randint(2, 6)
    u1_new = u1 + random.randint(2, 3)
    t2_new = t2 + random.randint(1, 2)
    # M = a u1 + t2 b, N = a u1_new + t2_new b -> M < N
    cM = u1 + t2 * 10
    cN = u1_new + t2_new * 10
    diff_MN = cN - cM
    a0 = random.randint(2, 8)
    b0 = random.randint(1, 9)
    M_val = (a0 * 10 + u1) + (t2 * 10 + b0)
    N_val = (a0 * 10 + u1_new) + (t2_new * 10 + b0)

    noidungcauhoi = (
        """Cho hai biểu thức $M = \\overline{a%s} + \\overline{%sb}$ và $N = \\overline{a%s} + \\overline{%sb}$ (với $a, b$ là các chữ số và $a \\neq 0$).
\\begin{enumEX}[a)]{1}
\\item Bằng cách phân tích cấu tạo thập phân của số tự nhiên, hãy so sánh $M$ và $N$ với mọi chữ số $a, b$.
\\item Tính giá trị của $M$ và $N$ khi $a = %s, b = %s$ và kiểm tra lại kết quả hiệu $N - M$.
\\end{enumEX}"""
        % (str(u1), str(t2), str(u1_new), str(t2_new), str(a0), str(b0))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Phân tích cấu tạo thập phân của từng số:\\
$M = (10a + %s) + (%s + b) = (10a + b) + %s$.\\
$N = (10a + %s) + (%s + b) = (10a + b) + %s$.\\
Vì $%s < %s$ nên với mọi chữ số $a, b$ ($a \\neq 0$), ta luôn có $(10a + b) + %s < (10a + b) + %s$, suy ra $M < N$ (và $N - M = %s - %s = %s$).
\\item Khi $a = %s$ và $b = %s$, ta có:\\
$M = %s + %s = %s$;\\
$N = %s + %s = %s$.\\
Kiểm tra lại hiệu: $N - M = %s - %s = %s$ (hoàn toàn khớp với kết quả tổng quát ở câu a)).
\\end{enumEX}"""
        % (
            str(u1), str(t2 * 10), str(cM),
            str(u1_new), str(t2_new * 10), str(cN),
            str(cM), str(cN), str(cM), str(cN), str(cN), str(cM), str(diff_MN),
            str(a0), str(b0),
            str(a0 * 10 + u1), str(t2 * 10 + b0), str(M_val),
            str(a0 * 10 + u1_new), str(t2_new * 10 + b0), str(N_val),
            str(N_val), str(M_val), str(diff_MN),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
