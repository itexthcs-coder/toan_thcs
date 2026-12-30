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


def bt_dang2_p4_b6_c8_hh6(self):
    pool = [
        ('\\dfrac{1}{4} \\text{ góc bẹt}', 45),
        ('\\dfrac{2}{3} \\text{ góc vuông}', 60),
        ('\\dfrac{1}{2} \\text{ góc bẹt}', 90),
        ('\\dfrac{5}{6} \\text{ góc bẹt}', 150),
        ('\\dfrac{3}{4} \\text{ góc bẹt}', 135),
        ('\\dfrac{2}{5} \\text{ góc bẹt}', 72),
    ]
    picked = random.sample(pool, 3)
    d_nhon = random.choice([28, 35, 50, 82])
    d_tu = random.choice([105, 118, 160])
    all_items = [
        ('A', '$%d^\\circ$' % d_nhon, d_nhon),
        ('B', '$%s$' % picked[0][0], picked[0][1]),
        ('C', '$%d^\\circ$' % d_tu, d_tu),
        ('D', '$%s$' % picked[1][0], picked[1][1]),
        ('E', '$%s$' % picked[2][0], picked[2][1]),
    ]
    while len(set(v for _, _, v in all_items)) < 5:
        d_nhon += 3
        d_tu += 4
        all_items[0] = ('A', '$%d^\\circ$' % d_nhon, d_nhon)
        all_items[2] = ('C', '$%d^\\circ$' % d_tu, d_tu)
    desc = '; '.join(['$\\widehat{%s} = %s$' % (n, s[1:-1]) for n, s, _ in all_items])
    ordered = sorted(all_items, key=lambda t: t[2])
    nhon_l = [n for n, _, v in ordered if 0 < v < 90]
    vuong_l = [n for n, _, v in ordered if v == 90]
    tu_l = [n for n, _, v in ordered if 90 < v < 180]
    noidungcauhoi = (
        'Cho năm góc với số đo sau đây: %s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo bằng độ của từng góc và phân loại các góc đó (góc nhọn, góc vuông, góc tù).\n'
        '\\item Sắp xếp năm góc đã cho theo thứ tự số đo tăng dần và tính tổng số đo của góc lớn nhất với góc nhỏ nhất.\n'
        '\\end{enumEX}'
    ) % desc
    conv_lines = '\\\\\n'.join(['$\\widehat{%s} = %d^\\circ$' % (n, v) for n, _, v in all_items])
    cls_parts = []
    if nhon_l:
        cls_parts.append('- Góc nhọn: ' + ', '.join(['$\\widehat{%s}$' % n for n in nhon_l]) + ';')
    if vuong_l:
        cls_parts.append('- Góc vuông: ' + ', '.join(['$\\widehat{%s}$' % n for n in vuong_l]) + ';')
    if tu_l:
        cls_parts.append('- Góc tù: ' + ', '.join(['$\\widehat{%s}$' % n for n in tu_l]) + '.')
    ord_str = ' < '.join(['$\\widehat{%s}$' % n for n, _, _ in ordered])
    deg_str = ' < '.join(['$%d^\\circ$' % v for _, _, v in ordered])
    sum_mm = ordered[0][2] + ordered[-1][2]
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số đo từng góc theo đơn vị độ là:\\\\\n%s.\\\\\nPhân loại góc:\\\\\n%s\n'
        '\\item Vì %s nên thứ tự số đo tăng dần là: %s.\\\\\n'
        'Tổng số đo của góc lớn nhất ($\\widehat{%s} = %d^\\circ$) và góc nhỏ nhất ($\\widehat{%s} = %d^\\circ$) là: $%d^\\circ + %d^\\circ = %d^\\circ$.\n'
        '\\end{enumEX}'
    ) % (conv_lines, '\\\\\n'.join(cls_parts), deg_str, ord_str, ordered[-1][0], ordered[-1][2], ordered[0][0], ordered[0][2], ordered[-1][2], ordered[0][2], sum_mm)
    return _p4_wrap(noidungcauhoi, loigiai)
