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
def bt_dang6_p4_b6_c9_ds6(self):
    while True:
        n0 = random.choice([20, 25, 40])
        k0 = random.randint(4, n0 // 2)
        m = random.choice([10, 15, 20, 25])
        r = random.randint(2, m - 2)
        n1 = n0 + m
        k1 = k0 + r
        b = random.choice([4, 5, 8, 10])
        a = random.randint(1, b - 1)
        if math.gcd(a, b) != 1:
            continue
        num = a * n1 - b * k1
        den = b - a
        if num > 0 and num % den == 0:
            x_ans = num // den
            f0 = Fraction(k0, n0)
            f1 = Fraction(k1, n1)
            if f0 != f1 and 2 <= x_ans <= 100 and n1 in (40, 50, 80, 100):
                break
    s_f0 = '\\dfrac{%d}{%d}' % (f0.numerator, f0.denominator)
    s_f1 = '\\dfrac{%d}{%d}' % (f1.numerator, f1.denominator)
    d0 = _fmt_dec(Decimal(k0) / Decimal(n0))
    d1 = _fmt_dec(Decimal(k1) / Decimal(n1))
    cmp_txt = 'tăng thêm' if f1 > f0 else 'giảm đi'
    diff_dec = _fmt_dec(abs(Decimal(k1) / Decimal(n1) - Decimal(k0) / Decimal(n0)))
    noidungcauhoi = (
        'Trong $%d$ lần thử đầu tiên của một phép thử ngẫu nhiên, sự kiện $E$ xảy ra $%d$ lần.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm ban đầu của sự kiện $E$ (dạng phân số tối giản và số thập phân).\n'
        '\\item Sau đó, người ta thực hiện thêm $%d$ lần nữa thì có thêm $%d$ lần sự kiện $E$ xảy ra. Tính xác suất thực nghiệm mới trên cả $%d$ lần thử và cho biết nó tăng hay giảm bao nhiêu so với ban đầu?\n'
        '\\item Muốn đưa xác suất thực nghiệm từ kết quả ở câu b đạt đúng $\\dfrac{%d}{%d}$, người ta thực hiện tiếp $x$ lần thử liên tiếp mà ở mọi lần đều xảy ra $E$. Tìm $x$.\n'
        '\\end{enumEX}'
    ) % (n0, k0, m, r, n1, a, b)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác suất thực nghiệm ban đầu là $\\dfrac{%d}{%d} = %s = %s$.\n'
        '\\item Sau $%d$ lần thử, số lần $E$ xảy ra là $%d + %d = %d$.\\\\\n'
        'Xác suất thực nghiệm mới là $\\dfrac{%d}{%d} = %s = %s$.\\\\\n'
        'So với ban đầu, xác suất thực nghiệm đã %s $|%s - %s| = %s$.\n'
        '\\item Theo bài ra ta có $\\dfrac{%d + x}{%d + x} = \\dfrac{%d}{%d} \\Rightarrow %d(%d + x) = %d(%d + x)$\\\\\n'
        '$\\Rightarrow %d + %dx = %d + %dx \\Rightarrow %dx = %d \\Rightarrow x = %d$.\\\\\n'
        'Vậy cần thêm $%d$ lần thử đều xảy ra $E$.\n'
        '\\end{enumEX}'
    ) % (
        k0, n0, s_f0, d0,
        n1, k0, r, k1,
        k1, n1, s_f1, d1,
        cmp_txt, d1, d0, diff_dec,
        k1, n1, a, b, b, k1, a, n1,
        b * k1, b, a * n1, a, b - a, a * n1 - b * k1, x_ans, x_ans
    )
    return _p4_wrap(noidungcauhoi, loigiai)
