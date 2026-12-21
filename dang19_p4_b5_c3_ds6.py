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

def bt_dang19_p4_b5_c3_ds6(self):
    k = random.choice([4, 5, 6])
    lcm_v = 12 if k in (4, 6) else 60
    tot_year = lcm_v * random.choice([-2, -1, 2])
    q1 = -random.randint(25, 45)
    q2 = random.randint(15, 38)
    q3 = -random.randint(20, 42)
    q4 = tot_year - (q1 + q2 + q3)
    per_month = tot_year // 12
    per_mem = tot_year // k

    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|c|c|c|}\n"
        "\\hline\n"
        "\\textbf{Thời gian} & Quý I & Quý II & Quý III & Quý IV \\\\\n"
        "\\hline\n"
        "\\textbf{Kết quả (triệu đồng)} & $%s$ & $+%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}"
        % (q1, q2, q3, (("+%s" % q4) if q4 >= 0 else str(q4)))
    )

    noidungcauhoi = (
        ("Một hợp tác xã gồm $%s$ thành viên góp vốn đều nhau. Kết quả kinh doanh trong $4$ quý của năm được thống kê (số dương chỉ lãi, số âm chỉ lỗ) như bảng sau:\n"
        + tbl + "\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính tổng kết quả kinh doanh cả năm và mức lợi nhuận trung bình mỗi tháng trong năm ($12$ tháng).\n"
        "\\item Khi chia đều kết quả cả năm cho $%s$ thành viên, mỗi thành viên nhận được hay phải chịu lỗ bao nhiêu triệu đồng?\n"
        "\\end{enumEX}")
        % (k, k)
    )

    yr_desc = "lãi $%s$ triệu đồng" % tot_year if tot_year > 0 else "lỗ $%s$ triệu đồng" % (-tot_year)
    mem_desc = "nhận về phần lãi $%s$ triệu đồng" % per_mem if per_mem > 0 else "phải chịu phần lỗ $%s$ triệu đồng" % (-per_mem)
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tổng kết quả kinh doanh cả năm là:\\\\"
        "$(%s) + %s + (%s) + %s = %s$ (triệu đồng), tức là cả năm %s.\\\\"
        "Mức lợi nhuận trung bình mỗi tháng ($12$ tháng) là: $%s : 12 = %s$ (triệu đồng).\n"
        "\\item Chia đều kết quả cả năm cho $%s$ thành viên:\\\\"
        "$%s : %s = %s$ (triệu đồng).\\\\"
        "Vậy mỗi thành viên %s."
        "\n\\end{enumEX}"
        % (q1, q2, q3, fmt_p(q4), tot_year, yr_desc, fmt_p(tot_year), per_month,
           k, fmt_p(tot_year), k, per_mem, mem_desc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
