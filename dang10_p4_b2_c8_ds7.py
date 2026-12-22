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

def bt_dang10_p4_b2_c8_ds7(self):
    # Dạng 10: Chia n tấm thẻ thành k nhóm bằng nhau và gộp nhóm thành 2 biến cố đồng khả năng
    configs = [
        (4, 2), (4, 3), (4, 4), (4, 5),
        (6, 2), (6, 3), (6, 4)
    ]
    k, m = random.choice(configs)
    n = k * m

    group_lines = []
    for g in range(k):
        start = g * m + 1
        end = (g + 1) * m
        nums = '; '.join(str(v) for v in range(start, end + 1))
        group_lines.append('- Nhóm $%s$: các số $%s$;' % (g + 1, nums))
    groups_str = '\\\\\n'.join(group_lines)
    groups_list_str = '; '.join(str(g + 1) for g in range(k))

    mode = random.choice(['half', 'parity'])
    if mode == 'half':
        e_groups = list(range(1, k // 2 + 1))
        f_groups = list(range(k // 2 + 1, k + 1))
        e_desc_nums = '$1$ đến $%s$' % (n // 2)
        f_desc_nums = '$%s$ đến $%s$' % (n // 2 + 1, n)
    else:
        e_groups = [g for g in range(1, k + 1) if g % 2 == 1]
        f_groups = [g for g in range(1, k + 1) if g % 2 == 0]
        e_cards = [str(v) for g in e_groups for v in range((g - 1) * m + 1, g * m + 1)]
        f_cards = [str(v) for g in f_groups for v in range((g - 1) * m + 1, g * m + 1)]
        e_desc_nums = '$%s$' % ('; '.join(e_cards))
        f_desc_nums = '$%s$' % ('; '.join(f_cards))

    e_g_text = ' hoặc '.join('Nhóm $%s$' % g for g in e_groups)
    f_g_text = ' hoặc '.join('Nhóm $%s$' % g for g in f_groups)
    half_n = n // 2

    noidungcauhoi = (
        'Một hộp chứa $%s$ tấm thẻ giống nhau đánh số từ $1$ đến $%s$. Rút ngẫu nhiên một tấm thẻ và phân loại vào $%s$ nhóm:\\\\\n'
        '%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $%s$ biến cố rơi vào Nhóm $%s$ là đồng khả năng và tìm xác suất của mỗi biến cố.\n'
        '\\item Xét biến cố $E$: ``Rút được thẻ thuộc %s\'\' và biến cố $F$: ``Rút được thẻ thuộc %s\'\'. Tìm xác suất của $E$ và $F$.\n'
        '\\end{enumEX}'
    ) % (n, n, k, groups_str, k, groups_list_str, e_g_text, f_g_text)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cả $%s$ tấm thẻ đều đồng khả năng, trong khi mỗi nhóm đều gồm đúng $%s$ tấm thẻ nên khả năng rút được thẻ thuộc mỗi nhóm là như nhau ($%s$ biến cố đồng khả năng). Mặt khác mỗi lần rút luôn rơi vào duy nhất một trong $%s$ nhóm, nên xác suất rơi vào mỗi nhóm bằng $\\dfrac{1}{%s}$.\n'
        '\\item Biến cố $E$ gồm $%s$ tấm thẻ (%s) và biến cố $F$ cũng gồm $%s$ tấm thẻ (%s), nên $E$ và $F$ đồng khả năng. Vì luôn xảy ra duy nhất $E$ hoặc $F$ nên $P(E) = P(F) = \\dfrac{1}{2}$.\n'
        '\\end{enumEX}'
    ) % (n, m, k, k, k, half_n, e_desc_nums, half_n, f_desc_nums)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
