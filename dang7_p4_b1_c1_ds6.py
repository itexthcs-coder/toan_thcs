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


def bt_dang7_p4_b1_c1_ds6(self):
    a = random.randint(3, 8)
    k = random.randint(5, 8)
    m = a + k + 1
    A_list = list(range(a + 1, m))
    p = a + 3
    B_list = list(range(1, p + 1))
    C_list = [v for v in A_list if v in B_list]

    noidungcauhoi = (
        """Cho tập hợp $A = \\{x \\in \\mathbb{N} \\mid %s < x < m\\}$ (với $m \\in \\mathbb{N}$) và tập hợp $B = \\{x \\in \\mathbb{N}^* \\mid x \\le %s\\}$.
\\begin{enumEX}[a)]{1}
\\item Tìm $m$ để tập hợp $A$ có đúng $%s$ phần tử.
\\item Với giá trị $m$ vừa tìm được ở câu a), hãy liệt kê tất cả các phần tử của $A$, $B$ và tìm tập hợp giao $C = A \\cap B$.
\\end{enumEX}"""
        % (str(a), str(p), str(k))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Các phần tử của tập hợp $A$ là các số tự nhiên liên tiếp bắt đầu từ $%s + 1 = %s$ đến $m - 1$.\\\\
Để tập hợp $A$ có đúng $%s$ phần tử, ta phải có:\\\\
$(m - 1) - %s + 1 = %s \\Rightarrow m - %s = %s \\Rightarrow m = %s$.
\\item Với $m = %s$, ta có:\\\\
$A = \\{x \\in \\mathbb{N} \\mid %s < x < %s\\} = \\{%s\\}$;\\\\
$B = \\{x \\in \\mathbb{N}^* \\mid x \\le %s\\} = \\{%s\\}$.\\\\
Giao của hai tập hợp $A$ và $B$ là tập hợp gồm các phần tử chung:\\\\
$C = A \\cap B = \\{%s\\}$.
\\end{enumEX}"""
        % (str(a), str(a + 1), str(k), str(a + 1), str(k), str(a + 1), str(k), str(m),
           str(m), str(a), str(m), '; '.join(str(v) for v in A_list),
           str(p), '; '.join(str(v) for v in B_list),
           '; '.join(str(v) for v in C_list))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
