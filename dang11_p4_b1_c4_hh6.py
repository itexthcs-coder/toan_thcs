# -*- coding: utf-8 -*-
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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang11_p4_b1_c4_hh6(self):
    # Chon don vi u -> hinh chu nhat kich thuoc (5u) x (2u) -> cat 2 hinh vuong (2u x 2u) va 2 hinh vuong (u x u)!
    u = random.randint(2, 10)
    W = 2 * u
    L = 5 * u
    dt_hcn = L * W
    dt_2u = W * W
    dt_u = u * u
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (5,2);\n'
        '\\draw[line width=1pt] (2,0)--(2,2) (4,0)--(4,2) (4,1)--(5,1);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho một tờ giấy hình chữ nhật có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$. Người ta liên tiếp cắt đi từ tờ giấy những hình vuông có cạnh lớn nhất có thể cho đến khi toàn bộ tờ giấy được chia hết thành các hình vuông (như minh họa trên hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lần cắt thứ nhất và thứ hai tạo ra được những hình vuông có cạnh bằng bao nhiêu xăng-ti-mét?\n'
        '\\item Phần giấy còn lại tiếp tục cắt được những hình vuông nào? Lập bảng thống kê số lượng, cạnh và diện tích từng loại hình vuông.\n'
        '\\item Kiểm tra lại tổng diện tích tất cả các hình vuông cắt được có bằng diện tích tờ giấy ban đầu không.\n'
        '\\end{enumEX}' % (L, W, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lần cắt thứ nhất: hình vuông lớn nhất có cạnh bằng chiều rộng $%s\\text{ cm}$. Chiều dài phần còn lại là $%s - %s = %s\\text{ (cm)}$.\\\\\n'
        'Lần cắt thứ hai: tiếp tục cắt được một hình vuông cạnh $%s\\text{ cm}$. Chiều dài phần còn lại là $%s - %s = %s\\text{ (cm)}$ (và chiều rộng vẫn là $%s\\text{ cm}$).\n'
        '\\item Mảnh giấy còn lại là hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, khi cắt theo đường chia đôi chiều rộng ta được đúng $2$ hình vuông có cạnh bằng $%s\\text{ cm}$.\\\\\n'
        'Bảng thống kê các hình vuông thu được:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|}\n'
        '\\hline\n'
        'Loại hình vuông & Số lượng & Độ dài cạnh & Diện tích $1$ hình \\\\\n'
        '\\hline\n'
        'Cỡ lớn & $2$ & $%s\\text{ cm}$ & $%s\\text{ cm}^2$ \\\\\n'
        '\\hline\n'
        'Cỡ nhỏ & $2$ & $%s\\text{ cm}$ & $%s\\text{ cm}^2$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Tổng diện tích tất cả các hình vuông cắt được là: $2 \\cdot %s + 2 \\cdot %s = %s + %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích tờ giấy hình chữ nhật ban đầu là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$. Vậy hai kết quả bằng nhau.\n'
        '\\end{enumEX}' % (
            W, L, W, L - W,
            W, L - W, W, u, W,
            W, u, u,
            W, dt_2u,
            u, dt_u,
            dt_2u, dt_u, 2 * dt_2u, 2 * dt_u, dt_hcn,
            L, W, dt_hcn
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
