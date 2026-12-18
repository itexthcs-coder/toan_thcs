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

def bt_dang6_p4_b1_c10_hh7(self):
    a = random.randint(3, 9)
    stp = 6 * a * a
    edge_sum = 12 * a
    V1 = a ** 3
    V2 = 8 * V1

    noidungcauhoi = (
        '''Cho hình lập phương $(H_1)$ có diện tích toàn phần bằng $%s\\text{ cm}^2$.
\\begin{enumEX}[a)]{1}
\\item Tìm độ dài một cạnh và tính tổng độ dài tất cả $12$ cạnh của hình lập phương $(H_1)$.
\\item Tính thể tích của hình lập phương $(H_1)$, từ đó tìm độ dài cạnh của hình lập phương $(H_2)$ có thể tích gấp $8$ lần thể tích của $(H_1)$.
\\end{enumEX}'''
        % str(stp)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Gọi độ dài cạnh của hình lập phương $(H_1)$ là $a\\text{ (cm)}$ ($a > 0$).\\\\
Vì $S_{\\text{tp}} = 6a^2 = %s$ nên $a^2 = \\dfrac{%s}{6} = %s \\Rightarrow a = %s\\text{ cm}$.\\\\
Tổng độ dài tất cả $12$ cạnh của $(H_1)$ là $12 \\cdot %s = %s\\text{ cm}$.
\\item Thể tích của $(H_1)$ là $V_1 = %s^3 = %s\\text{ cm}^3$.\\\\
Thể tích của $(H_2)$ là $V_2 = 8V_1 = 8 \\cdot %s^3 = (2 \\cdot %s)^3 = %s^3 = %s\\text{ cm}^3$.\\\\
Vậy độ dài cạnh của hình lập phương $(H_2)$ bằng $2 \\cdot %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(stp), str(stp), str(a * a), str(a), str(a), str(edge_sum), str(a), str(V1), str(a), str(a), str(2 * a), str(V2), str(a), str(2 * a))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
