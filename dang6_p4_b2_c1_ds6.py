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

ROMAN_30 = {
    1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
    6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X',
    11: 'XI', 12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'XV',
    16: 'XVI', 17: 'XVII', 18: 'XVIII', 19: 'XIX', 20: 'XX',
    21: 'XXI', 22: 'XXII', 23: 'XXIII', 24: 'XXIV', 25: 'XXV',
    26: 'XXVI', 27: 'XXVII', 28: 'XXVIII', 29: 'XXIX', 30: 'XXX',
}

def bt_dang6_p4_b2_c1_ds6(self):
    a, b, c = sorted(random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 3))
    # Số có 3 chữ số khác nhau trong đó chữ số b đứng ở hàng chục (giá trị 10*b)
    # Hàng trăm khác 0 nên hàng trăm chọn trong {a, c}; hàng chục cố định là b; hàng đơn vị chọn trong 2 chữ số còn lại (gồm 0 và chữ số khác)
    nums = sorted([
        100 * a + 10 * b + 0,
        100 * a + 10 * b + c,
        100 * c + 10 * b + 0,
        100 * c + 10 * b + a,
    ])
    min_n = nums[0]
    max_n = nums[-1]
    tong = min_n + max_n

    noidungcauhoi = (
        """Dùng bốn chữ số $0; %s; %s; %s$, xét các số tự nhiên có ba chữ số khác nhau sao cho chữ số $%s$ có giá trị bằng $%s$.
\\begin{enumEX}[a)]{1}
\\item Hãy viết tất cả các số tự nhiên thỏa mãn điều kiện trên.
\\item Tính tổng của số lớn nhất và số nhỏ nhất trong các số vừa viết được ở câu a).
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(b), str(10 * b))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Để chữ số $%s$ có giá trị bằng $%s = %s \\cdot 10$ thì chữ số $%s$ bắt buộc đứng ở hàng chục.\\\\
Chữ số hàng trăm phải khác $0$ và khác $%s$, nên hàng trăm có thể chọn $%s$ hoặc $%s$. Chữ số hàng đơn vị là một trong hai chữ số còn lại (kể cả $0$).\\\\
Ta viết được tất cả $4$ số thỏa mãn là: $%s$.
\\item Trong các số vừa lập được, số lớn nhất là $%s$ và số nhỏ nhất là $%s$.\\\\
Tổng của chúng là: $%s + %s = %s$.
\\end{enumEX}"""
        % (str(b), str(10 * b), str(b), str(b),
           str(b), str(a), str(c),
           ', '.join(str(v) for v in nums),
           str(max_n), str(min_n),
           str(max_n), str(min_n), fmt_int_space(tong))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
