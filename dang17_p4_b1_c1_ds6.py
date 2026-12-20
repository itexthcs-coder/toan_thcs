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


def bt_dang17_p4_b1_c1_ds6(self):
    pairs = [
        ('NHA TRANG', 'HA LONG', ['N', 'H', 'A', 'T', 'R', 'G'], ['H', 'A', 'L', 'O', 'N', 'G'], ['N', 'H', 'A', 'G'], ['T', 'R']),
        ('CAM RANH', 'NHA TRANG', ['C', 'A', 'M', 'R', 'N', 'H'], ['N', 'H', 'A', 'T', 'R', 'G'], ['N', 'H', 'A', 'R'], ['C', 'M']),
        ('VINH HA LONG', 'CAM RANH', ['V', 'I', 'N', 'H', 'A', 'L', 'O', 'G'], ['C', 'A', 'M', 'R', 'N', 'H'], ['N', 'H', 'A'], ['V', 'I', 'L', 'O', 'G']),
    ]
    w1, w2, s1, s2, both, only_1 = random.choice(pairs)
    raw1 = [c for c in w1 if c != ' ']

    noidungcauhoi = (
        """Gọi $M$ là tập hợp các chữ cái khác nhau xuất hiện trong tên địa danh ``%s\'\' và $K$ là tập hợp các chữ cái khác nhau xuất hiện trong tên địa danh ``%s\'\'.
\\begin{enumEX}[a)]{1}
\\item Nếu một bạn viết $M = \\{%s\\}$ thì cách viết đó đúng hay sai? Vì sao? Hãy viết lại đúng tập hợp $M$ và $K$ bằng cách liệt kê các phần tử.
\\item Tìm tập hợp giao $M \\cap K$ gồm các chữ cái chung của hai tên địa danh và chỉ ra các chữ cái thuộc $M$ nhưng không thuộc $K$.
\\end{enumEX}"""
        % (w1, w2, '; '.join(raw1))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Cách viết $M = \\{%s\\}$ là \\textbf{sai} vì trong mô tả tập hợp bằng cách liệt kê phần tử, mỗi phần tử chỉ được viết một lần (không viết lặp các chữ cái xuất hiện nhiều lần).\\\\
Cách viết đúng là:\\\\
$M = \\{%s\\}$ (có $%s$ phần tử);\\\\
$K = \\{%s\\}$ (có $%s$ phần tử).
\\item So sánh hai tập hợp $M$ và $K$:
\\begin{itemize}
\\item Các chữ cái chung tạo thành tập hợp giao: $M \\cap K = \\{%s\\}$.
\\item Các chữ cái thuộc $M$ nhưng không thuộc $K$ gồm: $%s$.
\\end{itemize}
\\end{enumEX}"""
        % ('; '.join(raw1),
           '; '.join(s1), str(len(s1)),
           '; '.join(s2), str(len(s2)),
           '; '.join(both), '; '.join(only_1))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
