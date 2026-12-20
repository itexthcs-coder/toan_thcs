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


def bt_dang2_p4_b1_c1_ds6(self):
    n = random.randint(4, 7)
    A_list = list(range(0, n))
    B_list = list(range(1, n + 1))
    chung = list(range(1, n))

    noidungcauhoi = (
        """Cho hai tập hợp $A = \\{x \\in \\mathbb{N} \\mid x < %s\\}$ và $B = \\{x \\in \\mathbb{N}^* \\mid x \\le %s\\}$.
\\begin{enumEX}[a)]{1}
\\item Viết hai tập hợp $A$ và $B$ bằng cách liệt kê các phần tử và cho biết mỗi tập hợp có bao nhiêu phần tử.
\\item Chỉ ra phần tử thuộc $A$ nhưng không thuộc $B$, phần tử thuộc $B$ nhưng không thuộc $A$, và tập hợp $C = A \\cap B$.
\\end{enumEX}"""
        % (str(n), str(n))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Liệt kê các phần tử của hai tập hợp:
\\begin{itemize}
\\item Vì $\\mathbb{N}$ gồm cả số $0$ và $x < %s$ nên $A = \\{%s\\}$, có $%s$ phần tử.
\\item Vì $\\mathbb{N}^*$ gồm các số tự nhiên khác $0$ và $x \\le %s$ nên $B = \\{%s\\}$, có $%s$ phần tử.
\\end{itemize}
\\item So sánh hai tập hợp $A$ và $B$:
\\begin{itemize}
\\item Phần tử thuộc $A$ nhưng không thuộc $B$ là số $0$.
\\item Phần tử thuộc $B$ nhưng không thuộc $A$ là số $%s$.
\\item Các phần tử chung của $A$ và $B$ lập thành tập $C = A \\cap B = \\{%s\\}$.
\\end{itemize}
\\end{enumEX}"""
        % (str(n), '; '.join(str(v) for v in A_list), str(len(A_list)),
           str(n), '; '.join(str(v) for v in B_list), str(len(B_list)),
           str(n), '; '.join(str(v) for v in chung))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
