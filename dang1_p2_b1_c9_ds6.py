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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang1_p2_b1_c9_ds6(self):
    c1, c2, c3 = random.choice([(3, 4, 6), (3, 4, 5), (4, 5, 6)])
    p1_v, p2_v, p3_v = random.sample(range(12, 30), 3)
    noidungcauhoi = (
        'Bảng sau thống kê các thông tin về ba hình phẳng $H_1, H_2, H_3$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Kí hiệu hình & Tên gọi & Số cạnh & Chu vi ($\\text{cm}$) \\\\\n'
        '\\hline\n'
        '$H_1$ & Tam giác đều & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '$H_2$ & Hình vuông & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '$H_3$ & Đa giác đều & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Xét tính đúng sai của các nhận định sau về các cột dữ liệu trong bảng:'
    ) % (c1, p1_v, c2, p2_v, c3, p3_v)
    p1 = (
        ('\\True Cột "Số cạnh" và cột "Chu vi" chứa các dữ liệu là số (số liệu)',
         'Đúng. Các thông tin ở cột Số cạnh ($%d, %d, %d$) và cột Chu vi ($%d, %d, %d$) đều biểu diễn bằng số nên là số liệu.' % (c1, c2, c3, p1_v, p2_v, p3_v)),
        ('Cả ba cột "Tên gọi", "Số cạnh" và "Chu vi" đều chứa số liệu',
         'Sai. Cột "Tên gọi" chứa tên các hình bằng chữ nên không phải là số liệu.'),
    )
    p2 = (
        ('\\True Dữ liệu ở cột "Tên gọi" là dữ liệu không phải là số',
         'Đúng. Tên các hình (Tam giác đều, Hình vuông, Đa giác đều) là dữ liệu chữ, không phải số liệu.'),
        ('Dữ liệu ở cột "Số cạnh" không phải là số liệu',
         'Sai. Cột "Số cạnh" gồm các số tự nhiên $%d, %d, %d$ nên là dãy số liệu.' % (c1, c2, c3)),
    )
    p3 = (
        ('\\True Số liệu chu vi lớn nhất trong bảng là $%d\\text{ cm}$' % max(p1_v, p2_v, p3_v),
         'Đúng. So sánh ba số liệu chu vi $%d, %d, %d$, giá trị lớn nhất là $%d\\text{ cm}$.' % (p1_v, p2_v, p3_v, max(p1_v, p2_v, p3_v))),
        ('Tổng số cạnh của cả ba hình trong bảng là $%d$' % (c1 + c2 + c3 + 2),
         'Sai. Tổng số cạnh là $%d + %d + %d = %d$.' % (c1, c2, c3, c1 + c2 + c3)),
    )
    p4 = (
        ('\\True Bảng dữ liệu trên chứa đồng thời cả hai loại: số liệu và dữ liệu không phải là số',
         'Đúng. Bảng có cột tên/kí hiệu không phải số và các cột số cạnh, chu vi là số liệu.'),
        ('Mọi dữ liệu trong bảng thống kê đều bắt buộc phải là số nguyên dương',
         'Sai. Dữ liệu thống kê có thể là dữ liệu không phải là số (như cột Tên gọi).'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
