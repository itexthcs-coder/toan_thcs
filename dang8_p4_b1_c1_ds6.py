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


def bt_dang8_p4_b1_c1_ds6(self):
    # A = {a; b; c}, B = {a; c; 2x + k} với a, b, c phân biệt
    # Đảm bảo b - k chẵn dương => x_ans = (b - k) // 2
    a = random.randint(2, 6)
    d = random.randint(3, 8)
    b = a + 2 * random.randint(3, 6) + (0 if a % 2 == 0 else 1)  # b chẵn
    c = b + random.randint(3, 7)
    # b chẵn, chọn k chẵn < b -> x_ans = (b - k) // 2 >= 1
    if b % 2 == 1:
        b += 1
    if c <= b:
        c = b + 3
    k = random.choice([2, 4])
    x_ans = (b - k) // 2
    # Đảm bảo 2x+k khi bằng b sẽ khác a, c -> đúng!

    noidungcauhoi = (
        """Cho hai tập hợp $A = \\{%s; %s; %s\\}$ và $B = \\{%s; %s; 2x + %s\\}$ (với $x \\in \\mathbb{N}$).
\\begin{enumEX}[a)]{1}
\\item Hỏi phần tử $2x + %s$ trong tập hợp $B$ cần khác những giá trị nào để tập hợp $B$ có đúng $3$ phần tử?
\\item Tìm số tự nhiên $x$ sao cho hai tập hợp $A$ và $B$ chứa đúng các phần tử giống hệt nhau.
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(a), str(c), str(k), str(k))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Trong cách viết một tập hợp, mỗi phần tử chỉ xuất hiện một lần. Do đó để tập hợp $B = \\{%s; %s; 2x + %s\\}$ có đúng $3$ phần tử phân biệt thì $2x + %s$ phải khác $%s$ và khác $%s$.
\\item Hai tập hợp $A$ và $B$ đã có chung hai phần tử là $%s$ và $%s$. Để $A$ và $B$ chứa các phần tử giống hệt nhau thì phần tử còn lại của hai tập hợp phải bằng nhau:\\\\
$2x + %s = %s \\Rightarrow 2x = %s - %s = %s \\Rightarrow x = %s : 2 = %s$.\\\\
Kiểm tra lại với $x = %s$, ta có $2x + %s = %s$ (khác $%s$ và $%s$), nên $B = \\{%s; %s; %s\\}$ trùng hoàn toàn với các phần tử của $A$. Vậy $x = %s$.
\\end{enumEX}"""
        % (str(a), str(c), str(k), str(k), str(a), str(c),
           str(a), str(c),
           str(k), str(b), str(b), str(k), str(b - k), str(b - k), str(x_ans),
           str(x_ans), str(k), str(b), str(a), str(c), str(a), str(c), str(b), str(x_ans))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
