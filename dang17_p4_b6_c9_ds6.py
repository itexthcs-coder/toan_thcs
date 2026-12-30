import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang17_p4_b6_c9_ds6(self):
    while True:
        n1, n2, n3 = random.choice([(40, 50, 50), (25, 40, 50), (40, 50, 80), (40, 80, 50)])
        k1 = random.randint(int(0.75 * n1), n1 - 2)
        k2 = random.randint(int(0.70 * n2), n2 - 2)
        k3 = random.randint(int(0.65 * n3), n3 - 5)
        n_tot = n1 + n2 + n3
        k_tot = k1 + k2 + k3
        # Ensure clean target % for Lot 3 extra all-ok items
        target_pct = 90
        rem_num = target_pct * n3 - 100 * k3
        if rem_num > 0 and rem_num % (100 - target_pct) == 0:
            x_add = rem_num // (100 - target_pct)
            if 5 <= x_add <= 100 and len({Fraction(k1, n1), Fraction(k2, n2), Fraction(k3, n3)}) == 3:
                break
    fmt = lambda k, d: ('\\dfrac{%d}{%d}' % (Fraction(k, d).numerator, Fraction(k, d).denominator), _fmt_dec(Decimal(k * 100) / Decimal(d)))
    f1, p1 = fmt(k1, n1)
    f2, p2 = fmt(k2, n2)
    f3, p3 = fmt(k3, n3)
    ftot = Fraction(k_tot, n_tot)
    s_ftot = '\\dfrac{%d}{%d}' % (ftot.numerator, ftot.denominator)
    ptot_raw = Decimal(k_tot * 100) / Decimal(n_tot)
    s_raw_17 = format(ptot_raw.normalize(), 'f')
    if '.' not in s_raw_17 or len(s_raw_17.split('.')[1]) <= 2:
        ptot_disp = '= %s\\%%' % _fmt_dec(ptot_raw)
    else:
        ptot_disp = '\\approx %s\\%%' % _fmt_dec(ptot_raw.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    best = 1 if Fraction(k1, n1) > Fraction(k2, n2) and Fraction(k1, n1) > Fraction(k3, n3) else (2 if Fraction(k2, n2) > Fraction(k3, n3) else 3)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\nLô hàng & Lô $1$ & Lô $2$ & Lô $3$ \\\\\n\\hline\nSố sản phẩm kiểm tra & $%d$ & $%d$ & $%d$ \\\\\n\\hline\nSố sản phẩm đạt chuẩn & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (n1, n2, n3, k1, k2, k3)
    noidungcauhoi = (
        'Một cơ sở sản xuất kiểm tra chất lượng ở $3$ lô sản phẩm và thu được bảng số liệu:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm của sự kiện “Sản phẩm đạt chuẩn” ở từng lô (dạng phân số tối giản và phần trăm).\n'
        '\\item Lô nào có xác suất thực nghiệm đạt chuẩn cao nhất? Tính xác suất thực nghiệm đạt chuẩn chung của cả $3$ lô (dạng phân số tối giản, làm tròn tỉ số phần trăm đến hàng phần mười nếu không chia hết).\n'
        '\\item Nếu kiểm tra bổ sung thêm $x$ sản phẩm ở Lô $3$ và tất cả $x$ sản phẩm này đều đạt chuẩn để xác suất thực nghiệm đạt chuẩn của Lô $3$ đạt đúng $90\\%%$, hãy tìm $x$.\n'
        '\\end{enumEX}'
    ) % tbl
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác suất thực nghiệm đạt chuẩn của từng lô:\\\\\n'
        '- Lô $1$: $\\dfrac{%d}{%d} = %s = %s\\%%$; Lô $2$: $\\dfrac{%d}{%d} = %s = %s\\%%$; Lô $3$: $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item So sánh ba tỉ số trên thấy Lô $%d$ có xác suất thực nghiệm đạt chuẩn cao nhất.\\\\\n'
        'Tính chung cả $3$ lô có $%d + %d + %d = %d$ sản phẩm đạt chuẩn trên $%d + %d + %d = %d$ sản phẩm kiểm tra, xác suất là $\\dfrac{%d}{%d} = %s %s$.\n'
        '\\item Ta có $\\dfrac{%d + x}{%d + x} = \\dfrac{90}{100} = \\dfrac{9}{10} \\Rightarrow 10(%d + x) = 9(%d + x)$\\\\\n'
        '$\\Rightarrow %d + 10x = %d + 9x \\Rightarrow x = %d$. Vậy cần kiểm tra bổ sung $%d$ sản phẩm đạt chuẩn.\n'
        '\\end{enumEX}'
    ) % (
        k1, n1, f1, p1, k2, n2, f2, p2, k3, n3, f3, p3,
        best, k1, k2, k3, k_tot, n1, n2, n3, n_tot, k_tot, n_tot, s_ftot, ptot_disp,
        k3, n3, k3, n3, 10 * k3, 9 * n3, x_add, x_add
    )
    return _p4_wrap(noidungcauhoi, loigiai)
