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

def bt_dang18_p4_b2_c1_ds7(self):
    # Dạng 18: Bài toán Kinh doanh – Tính giá bán và lợi nhuận thương mại
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        qty = random.choice([120, 150, 180])
        p_in = Decimal(random.choice(['32.5', '34.5', '36.5']))
        m_loss = random.choice([12, 15])
        p_out = Decimal(random.choice(['42', '44', '45']))
        
        cost = Decimal(qty) * p_in
        qty_good = qty - (qty // m_loss)
        rev = Decimal(qty_good) * p_out
        profit = rev - cost
        
        noidungcauhoi = (
            "Một cửa hàng trái cây nhập về một lô táo với thông tin chi tiết được ghi lại trong bảng dưới đây:\\*\n"
            "\\begin{center}\n"
            "\\begin{tabular}{|l|c|}\n"
            "\\hline\n"
            "\\textbf{Hạng mục} & \\textbf{Số liệu} \\\\ \\hline\n"
            "Khối lượng nhập ban đầu & $%d\\text{ kg}$ \\\\ \\hline\n"
            "Giá nhập gốc & $%s$ nghìn đồng/kg \\\\ \\hline\n"
            "Tỉ lệ táo bị hỏng không bán được & $\\dfrac{1}{%d}$ khối lượng nhập \\\\ \\hline\n"
            "Giá bán ra phần táo đạt chuẩn & $%s$ nghìn đồng/kg \\\\ \\hline\n"
            "\\end{tabular}\n"
            "\\end{center}\\*\n"
            "Hỏi sau khi bán hết toàn bộ số táo đạt chuẩn, cửa hàng thu được lợi nhuận là bao nhiêu nghìn đồng?"
            % (qty, fmt_dec(p_in), m_loss, fmt_dec(p_out))
        )
        
        loigiai = (
            "- Tổng số tiền vốn cửa hàng bỏ ra để nhập lô táo ban đầu là:\\*\n"
            "$%d \\cdot %s = %s$ (nghìn đồng).\\*\n"
            "- Khối lượng táo đạt chuẩn còn lại để bán là:\\*\n"
            "$%d \\cdot \\left(1 - \\dfrac{1}{%d}\\right) = %d \\cdot \\dfrac{%d}{%d} = %d\\text{ (kg)}$.\\*\n"
            "- Tổng doanh thu khi bán hết số táo đạt chuẩn là:\\*\n"
            "$%d \\cdot %s = %s$ (nghìn đồng).\\*\n"
            "- Lợi nhuận cửa hàng thu được sau khi bán hết lô táo là:\\*\n"
            "$%s - %s = %s$ (nghìn đồng)."
            % (qty, fmt_dec(p_in), fmt_dec(cost),
               qty, m_loss, qty, m_loss - 1, m_loss, qty_good,
               qty_good, fmt_dec(p_out), fmt_dec(rev),
               fmt_dec(rev), fmt_dec(cost), fmt_dec(profit))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang18_p4_b2_c1_ds7(None))
