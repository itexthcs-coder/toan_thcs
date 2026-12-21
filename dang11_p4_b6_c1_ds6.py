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

def bt_dang11_p4_b6_c1_ds6(self):
    noidungcauhoi = (
        """Xét các phép tính bình phương của các số gồm toàn chữ số $1$: $11^2$ và $111^2$.
\\begin{enumEX}[a)]{1}
\\item Tính giá trị của $11^2$ và $111^2$. Từ đó dự đoán kết quả của $1\\,111^2$ và $11\\,111^2$.
\\item Tính tổng các chữ số của $1\\,111^2$ và $11\\,111^2$, rồi viết các tổng đó dưới dạng lũy thừa bậc $2$.
\\end{enumEX}"""
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Thực hiện phép nhân: $11^2 = 11 \\cdot 11 = 121$; $111^2 = 111 \\cdot 111 = 12\\,321$.\\\\
Dự đoán quy luật (đối xứng tăng từ $1$ đến số lượng chữ số $1$ rồi giảm về $1$):\\\\
$1\\,111^2 = 1\\,234\\,321$ (kiểm tra bằng phép nhân: đúng);\\\\
$11\\,111^2 = 123\\,454\\,321$.
\\item Tổng các chữ số của $1\\,111^2 = 1\\,234\\,321$ là: $1 + 2 + 3 + 4 + 3 + 2 + 1 = 16 = 4^2$.\\\\
Tổng các chữ số của $11\\,111^2 = 123\\,454\\,321$ là: $1 + 2 + 3 + 4 + 5 + 4 + 3 + 2 + 1 = 25 = 5^2$.
\\end{enumEX}"""
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
