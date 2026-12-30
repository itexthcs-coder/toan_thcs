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


def bt_dang2_p4_b2_c9_ds6(self):
    base = random.choice([10, 20, 30])
    vals = [base, base + 2, base + 4, base + 6]
    freqs = [random.randint(3, 5) for _ in range(4)]
    tot_n = sum(freqs)
    raw = []
    for v, f in zip(vals, freqs):
        raw.extend([v] * f)
    random.shuffle(raw)
    sum_all = sum(v * f for v, f in zip(vals, freqs))
    avg_dec = (Decimal(sum_all) / Decimal(tot_n)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    avg_str = _fmt_dec(avg_dec)
    above = [v for v in raw if Decimal(v) > avg_dec]
    raw_txt = '; '.join('$%d$' % x for x in raw)
    noidungcauhoi = (
        'Cho dãy số liệu gồm $%d$ số tự nhiên:\\\\\n%s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê tần số cho bốn giá trị $%d, %d, %d, %d$.\n'
        '\\item Tính trung bình cộng của dãy số liệu trên (làm tròn đến chữ số thập phân thứ nhất và dùng dấu phẩy) rồi cho biết có bao nhiêu số trong dãy lớn hơn giá trị trung bình cộng vừa tìm được.\n'
        '\\end{enumEX}'
    ) % (tot_n, raw_txt, vals[0], vals[1], vals[2], vals[3])
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê tần số:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Giá trị & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Tần số & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Tổng các số trong dãy là: $%d \\cdot %d + %d \\cdot %d + %d \\cdot %d + %d \\cdot %d = %d$.\\\\\n'
        'Trung bình cộng bằng: $\\dfrac{%d}{%d} \\approx %s$.\\\\\n'
        'Số lượng các số lớn hơn $%s$ trong dãy là $%d$ số.\n'
        '\\end{enumEX}'
    ) % (vals[0], vals[1], vals[2], vals[3], freqs[0], freqs[1], freqs[2], freqs[3], vals[0], freqs[0], vals[1], freqs[1], vals[2], freqs[2], vals[3], freqs[3], sum_all, sum_all, tot_n, avg_str, avg_str, len(above))
    return _p4_wrap(noidungcauhoi, loigiai)
