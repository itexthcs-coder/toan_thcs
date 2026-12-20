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

def bt_dang20_p4_b5_c1_ds6(self):
    sl1, g1 = random.choice([3, 4, 5]), random.choice([25, 30, 35])
    sl2, g2 = random.choice([2, 3, 4]), random.choice([45, 50, 55])
    sl3, g3 = random.choice([4, 5, 6]), random.choice([12, 15, 18])
    t1, t2, t3 = sl1 * g1, sl2 * g2, sl3 * g3
    tong = t1 + t2 + t3
    so_to = (tong + 99) // 100
    dua = so_to * 100
    thua = dua - tong

    noidungcauhoi = (
        """Bác An đi siêu thị mua các mặt hàng được ghi trong bảng sau:
\\begin{center}
\\begin{tabular}{|l|c|c|}
\\hline
\\textbf{Mặt hàng} & \\textbf{Số lượng} & \\textbf{Đơn giá (nghìn đồng)} \\\\
\\hline
Gạo túi $2\\text{ kg}$ & $%s$ túi & $%s$ \\\\
\\hline
Dầu ăn chai $1\\text{ lít}$ & $%s$ chai & $%s$ \\\\
\\hline
Hộp sữa tươi & $%s$ hộp & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\begin{enumEX}[a)]{1}
\\item Tính tổng số tiền bác An phải trả cho hóa đơn trên (theo đơn vị nghìn đồng).
\\item Bác An chỉ mang theo các tờ tiền mệnh giá $100$ nghìn đồng. Hỏi bác cần đưa ít nhất bao nhiêu tờ $100$ nghìn đồng để thanh toán và được trả lại bao nhiêu tiền thừa?
\\end{enumEX}"""
        % (sl1, g1, sl2, g2, sl3, g3)
    )

    if tong % 100 == 0:
        div_msg = "Thực hiện phép chia $%s : 100 = %s$ (chia hết), nên bác An cần đưa đúng $%s$ tờ $100$ nghìn đồng (tổng $%s$ nghìn đồng) và không có tiền thừa ($0$ nghìn đồng)." % (tong, so_to, so_to, dua)
    else:
        div_msg = "Thực hiện phép chia $%s : 100$ được thương $%s$ và dư $%s$, nên bác An cần đưa ít nhất $%s + 1 = %s$ tờ $100$ nghìn đồng (tức $%s$ nghìn đồng).\\\\Số tiền thừa được trả lại là: $%s - %s = %s$ (nghìn đồng)." % (tong, tong // 100, tong % 100, tong // 100, so_to, dua, dua, tong, thua)

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Số tiền từng mặt hàng là:\\\\
- Gạo: $%s \\cdot %s = %s$ (nghìn đồng);\\\\
- Dầu ăn: $%s \\cdot %s = %s$ (nghìn đồng);\\\\
- Sữa tươi: $%s \\cdot %s = %s$ (nghìn đồng).\\\\
Tổng số tiền phải trả là: $%s + %s + %s = %s$ (nghìn đồng).
\\item %s
\\end{enumEX}"""
        % (sl1, g1, t1, sl2, g2, t2, sl3, g3, t3, t1, t2, t3, tong, div_msg)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
