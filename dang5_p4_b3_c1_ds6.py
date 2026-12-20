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
def bt_dang5_p4_b3_c1_ds6(self):
    k = random.randint(15, 48)
    s_tong = 3 * k
    n1, n2, n3 = k - 1, k, k + 1

    noidungcauhoi = (
        """Xét bài toán về các số tự nhiên liên tiếp:
\\begin{enumEX}[a)]{1}
\\item Tìm ba số tự nhiên liên tiếp biết tổng của chúng bằng $%s$, rồi viết tập hợp $A$ gồm ba số vừa tìm được.
\\item Chứng minh rằng tổng của ba số tự nhiên liên tiếp bất kì luôn chia hết cho $3$.
\\end{enumEX}"""
        % (str(s_tong))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Gọi ba số tự nhiên liên tiếp là $x - 1$; $x$; $x + 1$ (với $x \\in \\mathbb{N}^*$).\\
Theo đề bài, tổng của ba số là $%s$ nên:\\
$(x - 1) + x + (x + 1) = %s \\Rightarrow 3x = %s \\Rightarrow x = %s$.\\
Vậy ba số tự nhiên liên tiếp cần tìm là $%s; %s; %s$ và $A = \\{%s; %s; %s\\}$.
\\item Gọi ba số tự nhiên liên tiếp bất kì là $n$; $n + 1$; $n + 2$ (với $n \\in \\mathbb{N}$).\\
Tổng của ba số đó là:\\
$S = n + (n + 1) + (n + 2) = 3n + 3 = 3 \\cdot (n + 1)$.\\
Vì $3 \\vdots 3$ và $n + 1 \\in \\mathbb{N}$ nên $3 \\cdot (n + 1) \\vdots 3$.\\
Vậy tổng của ba số tự nhiên liên tiếp bất kì luôn chia hết cho $3$.
\\end{enumEX}"""
        % (
            str(s_tong), str(s_tong), str(s_tong), str(k),
            str(n1), str(n2), str(n3), str(n1), str(n2), str(n3),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
