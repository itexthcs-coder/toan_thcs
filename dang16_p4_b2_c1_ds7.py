# -*- coding: utf-8 -*-
"""
Created on Fri Dec 04 2026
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
from fractions import Fraction as frac
from random import randint, choice, shuffle
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_dec(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
    elif isinstance(val, float):
        s = format(Decimal(str(val)).normalize(), 'f')
    else:
        s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def fmt_frac(f):
    f = frac(f)
    if f.denominator == 1:
        return str(f.numerator)
    if f.numerator < 0:
        return "\\dfrac{-%d}{%d}" % (-f.numerator, f.denominator)
    return "\\dfrac{%d}{%d}" % (f.numerator, f.denominator)

def fmt_mixed(f):
    f = frac(f)
    sign = "-" if f < 0 else ""
    af = abs(f)
    q = af.numerator // af.denominator
    r = af.numerator % af.denominator
    if q == 0:
        return fmt_frac(f)
    if r == 0:
        return "%s%d" % (sign, q)
    return "%s%d\\dfrac{%d}{%d}" % (sign, q, r, af.denominator)

def bt_dang16_p4_b2_c1_ds7(self):
    # Dạng 16: Bài toán tài chính cá nhân – Quản lý số dư tài khoản và chi tiêu
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        s0 = Decimal(random.choice(['4.5', '5.5', '6.5', '7.5']))
        bonus = Decimal(random.choice(['2.4', '2.8', '3.2', '3.6']))
        
        s1 = s0 * Decimal('0.6')
        s2 = s1 + bonus
        s_final = s2 * Decimal('0.25')
        
        noidungcauhoi = (
            "Đầu tháng, tài khoản ngân hàng của anh Minh có số dư là $%s$ triệu đồng. Biến động giao dịch trong hai tuần đầu tháng được thống kê như bảng sau:\\*\n"
            "\\begin{center}\n"
            "\\begin{tabular}{|c|l|l|}\n"
            "\\hline\n"
            "\\textbf{Thời gian} & \\textbf{Giao dịch phát sinh} & \\textbf{Ghi chú} \\\\ \\hline\n"
            "Tuần 1 & Chi tiêu hết $\\dfrac{2}{5}$ số dư đầu tháng & Mua sắm thiết yếu \\\\ \\hline\n"
            "Tuần 2 & Nhận thưởng thêm $%s$ triệu đồng, sau đó chi $\\dfrac{3}{4}$ tổng số tiền hiện có & Đóng tiền nhà và sinh hoạt \\\\ \\hline\n"
            "\\end{tabular}\n"
            "\\end{center}\\*\n"
            "Hỏi sau hai tuần, số dư trong tài khoản của anh Minh còn lại bao nhiêu triệu đồng?"
            % (fmt_dec(s0), fmt_dec(bonus))
        )
        
        loigiai = (
            "- Số tiền anh Minh còn lại sau tuần thứ nhất là:\\*\n"
            "$%s - %s \\cdot \\dfrac{2}{5} = %s - %s = %s$ (triệu đồng).\\*\n"
            "- Tổng số tiền trong tài khoản sau khi nhận thưởng ở tuần thứ hai là:\\*\n"
            "$%s + %s = %s$ (triệu đồng).\\*\n"
            "- Số dư cuối cùng trong tài khoản sau khi đóng tiền nhà và sinh hoạt phí là:\\*\n"
            "$%s \\cdot \\left(1 - \\dfrac{3}{4}\\right) = %s \\cdot 0,25 = %s$ (triệu đồng)."
            % (fmt_dec(s0), fmt_dec(s0), fmt_dec(s0), fmt_dec(s0 * Decimal('0.4')), fmt_dec(s1),
               fmt_dec(s1), fmt_dec(bonus), fmt_dec(s2),
               fmt_dec(s2), fmt_dec(s2), fmt_dec(s_final))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang16_p4_b2_c1_ds7(None))
