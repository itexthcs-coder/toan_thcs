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
def bt_dang18_p4_b3_c1_ds6(self):
    t_toi = random.randint(450, 750)
    d1 = random.randint(80, 150)
    d2 = random.randint(100, 200)
    t_chieu = t_toi + d1
    t_sang = t_chieu + d2
    tong = t_toi + t_chieu + t_sang
    chi_tieu = tong - random.choice([50, 100, 150])

    noidungcauhoi = (
        """Theo dõi kết quả bán hàng trong ngày của một cửa hàng, người ta ghi nhận (số tiền đều là số tự nhiên tính theo nghìn đồng): số tiền thu được vào buổi sáng nhiều hơn buổi chiều; số tiền thu được vào buổi tối ít hơn buổi chiều.
\\begin{enumEX}[a)]{1}
\\item Dùng kí hiệu so sánh và tính chất bắc cầu để so sánh số tiền thu được của cửa hàng vào buổi sáng và buổi tối.
\\item Biết số tiền thu được vào buổi tối là $%s$ nghìn đồng, buổi chiều nhiều hơn buổi tối $%s$ nghìn đồng và buổi sáng nhiều hơn buổi chiều $%s$ nghìn đồng. Hãy tính tổng doanh thu cả ngày của cửa hàng và cho biết cửa hàng có đạt chỉ tiêu doanh thu tối thiểu $%s$ nghìn đồng không?
\\end{enumEX}"""
        % (fmt_int_space(t_toi), str(d1), str(d2), fmt_int_space(chi_tieu))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Gọi số tiền thu được của cửa hàng vào buổi sáng, buổi chiều, buổi tối lần lượt là $S, C, T$ (nghìn đồng).\\
Theo đề bài, ta có $T < C$ và $C < S$.\\
Áp dụng tính chất bắc cầu, suy ra $T < S$, nghĩa là số tiền thu được vào buổi sáng nhiều hơn số tiền thu được vào buổi tối.
\\item Số tiền thu được vào buổi chiều là: $%s + %s = %s$ (nghìn đồng).\\
Số tiền thu được vào buổi sáng là: $%s + %s = %s$ (nghìn đồng).\\
Tổng doanh thu cả ngày của cửa hàng là: $%s + %s + %s = %s$ (nghìn đồng).\\
Vì $%s \\ge %s$ nên cửa hàng đã đạt và vượt chỉ tiêu tối thiểu đề ra (vượt $%s$ nghìn đồng).
\\end{enumEX}"""
        % (
            fmt_int_space(t_toi), str(d1), fmt_int_space(t_chieu),
            fmt_int_space(t_chieu), str(d2), fmt_int_space(t_sang),
            fmt_int_space(t_toi), fmt_int_space(t_chieu), fmt_int_space(t_sang), fmt_int_space(tong),
            fmt_int_space(tong), fmt_int_space(chi_tieu), str(tong - chi_tieu),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
