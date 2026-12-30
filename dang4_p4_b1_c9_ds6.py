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


def bt_dang4_p4_b1_c9_ds6(self):
    pool = ['A', 'B', 'C', 'D']
    raw = [random.choice(pool) for _ in range(16)]
    cnts = {k: raw.count(k) for k in pool}
    while min(cnts.values()) == 0 or len(set(cnts.values())) < 3:
        raw = [random.choice(pool) for _ in range(16)]
        cnts = {k: raw.count(k) for k in pool}
    raw_txt = '; '.join('$%s$' % x for x in raw)
    mx = max(cnts.values())
    mn = min(cnts.values())
    mx_keys = [k for k, v in cnts.items() if v == mx]
    mn_keys = [k for k, v in cnts.items() if v == mn]
    noidungcauhoi = (
        'Kết quả $16$ lần chọn ngẫu nhiên một kí hiệu trong tập $\\{A; B; C; D\\}$ được ghi lại lần lượt như sau:\\\\\n%s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng kiểm đếm (dùng gạch $/$ cho mỗi lần xuất hiện) và bảng số liệu thống kê số lần xuất hiện của từng kí hiệu $A, B, C, D$.\n'
        '\\item Kí hiệu nào xuất hiện nhiều nhất, kí hiệu nào xuất hiện ít nhất và tổng số lần xuất hiện của hai nhóm đó chiếm bao nhiêu phần trăm trong $16$ lần?\n'
        '\\end{enumEX}'
    ) % raw_txt
    pct = Decimal((mx + mn) * 100) / Decimal(16)
    pct_str = _fmt_dec(pct.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng kiểm đếm và bảng số liệu thống kê:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|}\n'
        '\\hline\n'
        'Kí hiệu & Vạch kiểm đếm & Số lần xuất hiện \\\\\n'
        '\\hline\n'
        '$A$ & %s & $%d$ \\\\\n'
        '\\hline\n'
        '$B$ & %s & $%d$ \\\\\n'
        '\\hline\n'
        '$C$ & %s & $%d$ \\\\\n'
        '\\hline\n'
        '$D$ & %s & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Kí hiệu xuất hiện nhiều nhất là %s ($%d$ lần); kí hiệu xuất hiện ít nhất là %s ($%d$ lần).\\\\\n'
        'Khi tính với một đại diện mỗi loại, tổng của $2$ mức nhiều nhất và ít nhất là $%d + %d = %d$ lần, chiếm tỉ lệ: $\\dfrac{%d}{16} \\cdot 100\\%% = %s\\%%$.\n'
        '\\end{enumEX}'
    ) % ('/' * cnts['A'], cnts['A'], '/' * cnts['B'], cnts['B'], '/' * cnts['C'], cnts['C'], '/' * cnts['D'], cnts['D'], ', '.join('$%s$' % k for k in mx_keys), mx, ', '.join('$%s$' % k for k in mn_keys), mn, mx, mn, mx + mn, mx + mn, pct_str)
    return _p4_wrap(noidungcauhoi, loigiai)
