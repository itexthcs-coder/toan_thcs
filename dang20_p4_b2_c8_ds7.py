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

def bt_dang20_p4_b2_c8_ds7(self):
    # Dạng 20 (Ứng dụng thực tế): Hộp bóng hai màu (m đỏ, n xanh) - điều chỉnh để đồng khả năng & bốc thăm số
    m = random.choice([6, 8, 10])
    diff = random.choice([3, 4, 5])
    n = m + diff
    tot_new = 2 * n
    noidungcauhoi = ('Trong một hộp kín có $%s$ quả bóng màu đỏ và $%s$ quả bóng màu xanh có cùng kích thước và khối lượng. Lấy ngẫu nhiên một quả bóng từ hộp.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Hai biến cố "Lấy được quả bóng màu đỏ" và "Lấy được quả bóng màu xanh" có đồng khả năng không? Khả năng lấy được bóng màu nào lớn hơn?\n'
                     '\\item Cần bỏ thêm bao nhiêu quả bóng màu đỏ vào hộp để hai biến cố trên trở thành đồng khả năng? Khi đó xác suất lấy được bóng đỏ bằng bao nhiêu?\n'
                     '\\item Sau khi đã bỏ thêm bóng đỏ ở câu b), người ta đánh số riêng từng quả bóng trong hộp từ $1$ đến $%s$. Nếu lấy ngẫu nhiên một quả bóng thì xác suất lấy trúng quả bóng ghi số $1$ bằng bao nhiêu?\n'
                     '\\end{enumEX}' % (m, n, tot_new))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Vì số bóng xanh ($%s$ quả) nhiều hơn số bóng đỏ ($%s$ quả) nên hai biến cố trên không đồng khả năng; khả năng lấy được bóng màu xanh lớn hơn.\n'
               '\\item Để hai biến cố đồng khả năng, số bóng đỏ phải bằng số bóng xanh ($%s$ quả), nên cần bỏ thêm $%s - %s = %s$ quả bóng màu đỏ. Khi đó hai biến cố đồng khả năng và luôn xảy ra duy nhất một biến cố nên xác suất lấy được bóng đỏ bằng $\\dfrac{1}{2}$.\n'
               '\\item Sau khi thêm có tổng cộng $%s + %s = %s$ quả bóng đánh số phân biệt từ $1$ đến $%s$ đều đồng khả năng, nên xác suất lấy được quả bóng ghi số $1$ bằng $\\dfrac{1}{%s}$.\n'
               '\\end{enumEX}' % (n, m, n, n, m, diff, n, n, tot_new, tot_new, tot_new))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
