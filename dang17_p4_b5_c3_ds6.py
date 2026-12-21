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

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang17_p4_b5_c3_ds6(self):
    n_w = random.choice([180, 200, 240])
    d_w = random.choice([2, 3])
    n_m = random.choice([150, 170, 190])
    d_m = random.choice([3, 4])
    tot_dm = d_w * n_w + (-d_m) * n_m
    while tot_dm == 0 or abs(tot_dm) % 10 != 0:
        n_m += 10
        tot_dm = d_w * n_w + (-d_m) * n_m
    tot_m = tot_dm // 10 if tot_dm >= 0 else -((-tot_dm) // 10)
    days = random.randint(15, 25)
    tot_days_m = tot_m * days

    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|c|}\n"
        "\\hline\n"
        "\\textbf{Loại trang phục} & \\textbf{Số bộ may mỗi ngày} & \\textbf{Thay đổi chiều dài vải/bộ} \\\\\n"
        "\\hline\n"
        "Quần áo nữ & $%s$ bộ & Tăng $%s\\text{ dm}$ \\\\\n"
        "\\hline\n"
        "Quần áo nam & $%s$ bộ & Giảm $%s\\text{ dm}$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}"
        % (n_w, d_w, n_m, d_m)
    )
    noidungcauhoi = (
        "Một xí nghiệp may mặc áp dụng mẫu thiết kế mới. Sự thay đổi chiều dài vải (cùng khổ vải) cho mỗi ngày sản xuất được thống kê như bảng sau:\n"
        + tbl + "\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Viết lời giải thành một biểu thức số nguyên biểu thị tổng sự thay đổi chiều dài vải (tính theo đềximét) dùng mỗi ngày rồi tính giá trị của biểu thức đó.\n"
        "\\item Đổi kết quả ở câu a) sang đơn vị mét để kết luận lượng vải mỗi ngày tăng hay giảm bao nhiêu mét, rồi tính tổng lượng vải tăng hoặc giảm sau $%s$ ngày làm việc.\n"
        "\\end{enumEX}"
        % days
    )

    desc = "tăng thêm $%s\\text{ m}$" % tot_m if tot_m > 0 else "giảm đi $%s\\text{ m}$" % (-tot_m)
    desc_d = "tăng $%s\\text{ m}$" % tot_days_m if tot_days_m > 0 else "giảm $%s\\text{ m}$" % (-tot_days_m)
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Biểu thức số biểu thị độ thay đổi chiều dài vải mỗi ngày (dm) là:\\\\"
        "$%s \\cdot %s + (-%s) \\cdot %s = %s + (%s) = %s\\text{ (dm)}$.\n"
        "\\item Đổi sang mét: $%s\\text{ dm} = %s\\text{ m}$. Vậy mỗi ngày lượng vải dùng %s.\\\\"
        "Sau $%s$ ngày làm việc, lượng vải thay đổi là $%s \\cdot (%s) = %s\\text{ m}$ (tức %s)."
        "\n\\end{enumEX}"
        % (d_w, n_w, d_m, n_m, d_w * n_w, -d_m * n_m, tot_dm,
           tot_dm, tot_m, desc,
           days, days, tot_m, tot_days_m, desc_d)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
