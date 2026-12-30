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
def bt_dang11_p4_b6_c9_ds6(self):
    while True:
        n = random.choice([20, 25, 40, 50])
        a = random.choice([3, 4, 5])
        b = random.choice([1, 2])
        k = random.randint(int(0.25 * n), int(0.65 * n))
        T = a * k - b * (n - k)
        k_req = k + random.randint(3, 6)
        T_req = a * k_req - b * (n - k_req) - 1
        # Check k_req is indeed min integer with a*x - b*(n-x) >= T_req
        if k_req <= n - 2 and a * (k_req - 1) - b * (n - (k_req - 1)) < T_req <= a * k_req - b * (n - k_req):
            break
    fe = Fraction(k, n)
    fno = Fraction(n - k, n)
    fe_req = Fraction(k_req, n)
    fmt = lambda f: ('\\dfrac{%d}{%d}' % (f.numerator, f.denominator), _fmt_dec(Decimal(f.numerator * 100) / Decimal(f.denominator)))
    s_fe, p_fe = fmt(fe)
    s_fno, p_fno = fmt(fno)
    s_freq, p_freq = fmt(fe_req)
    noidungcauhoi = (
        'Một thí nghiệm thực hiện $%d$ lần theo quy ước: mỗi lần sự kiện $E$ xảy ra được cộng $%d$ điểm, mỗi lần $E$ không xảy ra bị trừ $%d$ điểm. '
        'Kết thúc $%d$ lần thử, tổng điểm đạt được là $%d$ điểm.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm số lần sự kiện $E$ xảy ra và số lần $E$ không xảy ra.\n'
        '\\item Tính xác suất thực nghiệm của sự kiện $E$ và sự kiện “$E$ không xảy ra”.\n'
        '\\item Để tổng điểm đạt ít nhất $%d$ điểm trong $%d$ lần thử đó thì sự kiện $E$ cần xảy ra tối thiểu bao nhiêu lần (tương ứng xác suất thực nghiệm tối thiểu là bao nhiêu)?\n'
        '\\end{enumEX}'
    ) % (n, a, b, n, T, T_req, n)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nếu cả $%d$ lần đều không xảy ra $E$ thì tổng điểm là $-%d \\cdot %d = %d$.\\\\\n'
        'Mỗi lần $E$ xảy ra thay cho không xảy ra làm tổng điểm tăng $%d + %d = %d$ điểm.\\\\\n'
        'Số lần $E$ xảy ra là: $(%d - (%d)) : %d = %d$ (lần).\\\\\n'
        'Số lần $E$ không xảy ra là: $%d - %d = %d$ (lần).\n'
        '\\item Xác suất thực nghiệm của $E$ là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        'Xác suất thực nghiệm của “$E$ không xảy ra” là $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item Gọi $x$ là số lần $E$ xảy ra ($x \\in \\mathbb{N}, x \\le %d$). Tổng điểm là $%dx - %d(%d - x) = %dx - %d$.\\\\\n'
        'Để đạt ít nhất $%d$ điểm cần $%dx - %d \\ge %d \\Rightarrow %dx \\ge %d \\Rightarrow x \\ge %d$ (vì $x$ nguyên).\\\\\n'
        'Vậy cần tối thiểu $%d$ lần, tương ứng xác suất thực nghiệm tối thiểu là $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (
        n, n, b, -b * n, a, b, a + b, T, -b * n, a + b, k, n, k, n - k,
        k, n, s_fe, p_fe, n - k, n, s_fno, p_fno,
        n, a, b, n, a + b, b * n,
        T_req, a + b, b * n, T_req, a + b, T_req + b * n, k_req,
        k_req, k_req, n, s_freq, p_freq
    )
    return _p4_wrap(noidungcauhoi, loigiai)
