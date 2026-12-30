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
def bt_dang5_p4_b6_c9_ds6(self):
    while True:
        n = random.choice([80, 100])
        weights = [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
        cnts = [max(1, round(n * w / 36.0) + random.randint(-1, 1)) for w in weights]
        cnts[5] += (n - sum(cnts))
        if min(cnts) >= 1 and sum(cnts) == n:
            break
    # sums 2..12 -> idx = s-2
    k_gt6 = sum(cnts[5:])   # 7..12
    k_le5 = sum(cnts[:4])   # 2..5
    primes_l = [2, 3, 5, 7, 11]
    k_pr = sum(cnts[s - 2] for s in primes_l)
    div4_l = [4, 8, 12]
    k_d4 = sum(cnts[s - 2] for s in div4_l)
    hdr_s = ' & '.join('$%d$' % s for s in range(2, 13))
    cnt_s = ' & '.join('$%d$' % c for c in cnts)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|c|c|c|c|c|}\n'
        '\\hline\nTổng số chấm & %s \\\\\n\\hline\nSố lần & %s \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (hdr_s, cnt_s)
    fmt = lambda k: ('\\dfrac{%d}{%d}' % (Fraction(k, n).numerator, Fraction(k, n).denominator), _fmt_dec(Decimal(k * 100) / Decimal(n)))
    f_gt6, p_gt6 = fmt(k_gt6)
    f_le5, p_le5 = fmt(k_le5)
    f_pr, p_pr = fmt(k_pr)
    f_d4, p_d4 = fmt(k_d4)
    noidungcauhoi = (
        'An gieo đồng thời hai con xúc xắc cân đối $%d$ lần và ghi lại bảng số lần xuất hiện theo tổng số chấm:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm của sự kiện “Tổng số chấm lớn hơn $6$” và sự kiện “Tổng số chấm không vượt quá $5$”.\n'
        '\\item Tính xác suất thực nghiệm của sự kiện “Tổng số chấm là số nguyên tố” và sự kiện “Tổng số chấm chia hết cho $4$”.\n'
        '\\end{enumEX}'
    ) % (n, tbl)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Tổng số chấm lớn hơn $6$ (gồm $7; 8; 9; 10; 11; 12$) có $%s = %d$ lần, nên xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Tổng số chấm không quá $5$ (gồm $2; 3; 4; 5$) có $%s = %d$ lần, nên xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item - Tổng là số nguyên tố (gồm $2; 3; 5; 7; 11$) có $%s = %d$ lần, xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Tổng chia hết cho $4$ (gồm $4; 8; 12$) có $%s = %d$ lần, xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (
        ' + '.join(str(x) for x in cnts[5:]), k_gt6, k_gt6, n, f_gt6, p_gt6,
        ' + '.join(str(x) for x in cnts[:4]), k_le5, k_le5, n, f_le5, p_le5,
        ' + '.join(str(cnts[s - 2]) for s in primes_l), k_pr, k_pr, n, f_pr, p_pr,
        ' + '.join(str(cnts[s - 2]) for s in div4_l), k_d4, k_d4, n, f_d4, p_d4
    )
    return _p4_wrap(noidungcauhoi, loigiai)
