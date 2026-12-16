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
        if val.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def fmt_set(vals):
    return '\\{' + '; '.join(fmt_num(v) for v in vals) + '\\}'

def bt_dang1_p4_b2_c8_ds7(self):
    # Dạng 1: Chuyển đổi ba dạng biểu diễn xác suất và sắp xếp mức độ khả năng xảy ra
    tu, mau, dec_a, pct_a = random.choice([(1, 4, Decimal('0.25'), 25), (3, 5, Decimal('0.6'), 60), (2, 5, Decimal('0.4'), 40)])
    dec_b, pct_b, frac_b = random.choice([(Decimal('0.35'), 35, frac(7, 20)), (Decimal('0.55'), 55, frac(11, 20))])
    pct_c, dec_c, frac_c = random.choice([(80, Decimal('0.8'), frac(4, 5)), (15, Decimal('0.15'), frac(3, 20))])

    noidungcauhoi = ('Cho ba biến cố $A, B, C$ có xác suất được biểu diễn lần lượt là: $P(A) = \\dfrac{%s}{%s}$; $P(B) = %s$; $P(C) = %s\\%%$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Hãy hoàn thành bảng chuyển đổi mỗi xác suất trên sang cả ba dạng: phân số tối giản, số thập phân và phần trăm:\n'
                     '\\begin{center}\n'
                     '\\begin{tabular}{|c|c|c|c|}\n'
                     '\\hline\n'
                     '\\textbf{Biến cố} & \\textbf{Phân số tối giản} & \\textbf{Số thập phân} & \\textbf{Phần trăm} \\\\\n'
                     '\\hline\n'
                     '$A$ & $\\dfrac{%s}{%s}$ & ? & ? \\\\\n'
                     '\\hline\n'
                     '$B$ & ? & $%s$ & ? \\\\\n'
                     '\\hline\n'
                     '$C$ & ? & ? & $%s\\%%$ \\\\\n'
                     '\\hline\n'
                     '\\end{tabular}\n'
                     '\\end{center}\n'
                     '\\item Sắp xếp ba biến cố $A, B, C$ theo thứ tự tăng dần về khả năng xảy ra.\n'
                     '\\end{enumEX}'
                     % (tu, mau, fmt_num(dec_b), pct_c, tu, mau, fmt_num(dec_b), pct_c))

    order = sorted([('A', pct_a), ('B', pct_b), ('C', pct_c)], key=lambda x_i: x_i[1])
    comp_tex = ' < '.join('%s\\%%' % v for _, v in order)
    order_names = ', '.join('$%s$' % n for n, _ in order)
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Bảng quy đổi đầy đủ:\n'
               '\\begin{center}\n'
               '\\begin{tabular}{|c|c|c|c|}\n'
               '\\hline\n'
               '\\textbf{Biến cố} & \\textbf{Phân số tối giản} & \\textbf{Số thập phân} & \\textbf{Phần trăm} \\\\\n'
               '\\hline\n'
               '$A$ & $\\dfrac{%s}{%s}$ & $%s$ & $%s\\%%$ \\\\\n'
               '\\hline\n'
               '$B$ & $%s$ & $%s$ & $%s\\%%$ \\\\\n'
               '\\hline\n'
               '$C$ & $%s$ & $%s$ & $%s\\%%$ \\\\\n'
               '\\hline\n'
               '\\end{tabular}\n'
               '\\end{center}\n'
               '\\item Vì $%s$ nên thứ tự tăng dần về khả năng xảy ra là: %s.\n'
               '\\end{enumEX}'
               % (tu, mau, fmt_num(dec_a), pct_a, fmt_num(frac_b), fmt_num(dec_b), pct_b, fmt_num(frac_c), fmt_num(dec_c), pct_c, comp_tex, order_names))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
