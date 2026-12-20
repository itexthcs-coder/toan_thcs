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


def bt_dang1_p4_b1_c1_ds6(self):
    a = random.randint(4, 10)
    b = a + random.randint(4, 6)
    elems = list(range(a + 1, b))
    s_elems = '; '.join(str(v) for v in elems)
    x_in1 = elems[0]
    x_in2 = elems[-1]
    x_out1 = a
    x_out2 = b + 1

    noidungcauhoi = (
        """Gọi $M$ là tập hợp các số tự nhiên lớn hơn $%s$ và nhỏ hơn $%s$.
\\begin{enumEX}[a)]{1}
\\item Hãy mô tả tập hợp $M$ bằng cả hai cách (liệt kê các phần tử và nêu dấu hiệu đặc trưng).
\\item Dùng kí hiệu $\\in$ hoặc $\\notin$ để cho biết mỗi số $%s; %s; %s; %s$ có thuộc tập hợp $M$ hay không?
\\end{enumEX}"""
        % (str(a), str(b), str(x_out1), str(x_in1), str(x_in2), str(x_out2))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Hai cách mô tả tập hợp $M$ là:
\\begin{itemize}
\\item Cách 1 (liệt kê các phần tử): $M = \\{%s\\}$.
\\item Cách 2 (nêu dấu hiệu đặc trưng): $M = \\{x \\in \\mathbb{N} \\mid %s < x < %s\\}$.
\\end{itemize}
\\item Đối chiếu với các phần tử của tập hợp $M$, ta có:\\\\
$%s \\notin M$ (vì $%s$ không lớn hơn $%s$);\\\\
$%s \\in M$;\\\\
$%s \\in M$;\\\\
$%s \\notin M$ (vì $%s > %s$).
\\end{enumEX}"""
        % (s_elems, str(a), str(b),
           str(x_out1), str(x_out1), str(a),
           str(x_in1), str(x_in2),
           str(x_out2), str(x_out2), str(b))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
