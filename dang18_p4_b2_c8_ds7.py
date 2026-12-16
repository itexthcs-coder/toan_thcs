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

def bt_dang18_p4_b2_c8_ds7(self):
    # Dạng 18 (Ứng dụng thực tế): Bản tin dự báo thời tiết 5 ngày (bảng dữ liệu Hình 8.2)
    p1 = random.choice([40, 45])
    p2 = random.choice([25, 30])
    p3 = 20
    p4 = random.choice([10, 15])
    p5 = p2
    noidungcauhoi = ('Bảng dưới đây ghi lại thông tin dự báo xác suất có mưa trong $5$ ngày liên tiếp tại một thành phố:\n'
                     '\\begin{center}\n'
                     '\\begin{tabular}{|c|c|c|c|c|c|}\n'
                     '\\hline\n'
                     '\\textbf{Ngày} & Thứ Hai & Thứ Ba & Thứ Tư & Thứ Năm & Thứ Sáu \\\\\n'
                     '\\hline\n'
                     '\\textbf{Xác suất mưa} & $%s\\%%$ & $%s\\%%$ & $\\dfrac{1}{5}$ & $%s\\%%$ & $0,%s$ \\\\\n'
                     '\\hline\n'
                     '\\end{tabular}\n'
                     '\\end{center}\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Hãy quy đổi tất cả các xác suất mưa trong bảng trên về cùng dạng phần trăm.\n'
                     '\\item Cho biết ngày nào có khả năng mưa nhiều nhất, ngày nào có khả năng mưa ít nhất và có hai ngày nào có cùng khả năng mưa hay không?\n'
                     '\\end{enumEX}' % (p1, p2, p4, p5))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Quy đổi về dạng phần trăm: Thứ Tư là $\\dfrac{1}{5} = 20\\%%$; Thứ Sáu là $0,%s = %s\\%%$.\\\\\n'
               'Vậy xác suất mưa $5$ ngày lần lượt là: Thứ Hai ($%s\\%%$), Thứ Ba ($%s\\%%$), Thứ Tư ($20\\%%$), Thứ Năm ($%s\\%%$), Thứ Sáu ($%s\\%%$).\n'
               '\\item So sánh các giá trị trên ($%s\\%% < 20\\%% < %s\\%% = %s\\%% < %s\\%%$):\\\\\n'
               '- Ngày có khả năng mưa nhiều nhất là Thứ Hai ($%s\\%%$).\\\\\n'
               '- Ngày có khả năng mưa ít nhất là Thứ Năm ($%s\\%%$).\\\\\n'
               '- Hai ngày có cùng khả năng mưa là Thứ Ba và Thứ Sáu (cùng bằng $%s\\%%$).\n'
               '\\end{enumEX}' % (p5, p5, p1, p2, p4, p5, p4, p2, p5, p1, p1, p4, p2))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
