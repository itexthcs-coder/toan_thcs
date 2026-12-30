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


def bt_dang14_p2_b1_c9_ds6(self):
    n_tot = random.choice([100, 200])
    p1_v, p2_v, p3_v = random.choice([(25, 35, 30), (20, 45, 25), (30, 40, 20)])
    p4_err = 100 - (p1_v + p2_v + p3_v) + 5
    p4_good = 100 - (p1_v + p2_v + p3_v)
    sum_err = p1_v + p2_v + p3_v + p4_err
    noidungcauhoi = (
        'Bảng sau thống kê tỉ lệ phần trăm $%d$ phần tử thuộc bốn tập hợp con rời nhau $K_1, K_2, K_3, K_4$ (hợp lại thành toàn bộ $%d$ phần tử):\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Tập hợp con & $K_1$ & $K_2$ & $K_3$ & $K_4$ \\\\\n'
        '\\hline\n'
        'Tỉ lệ phần trăm & $%d\\%%$ & $%d\\%%$ & $%d\\%%$ & $%d\\%%$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (n_tot, n_tot, p1_v, p2_v, p3_v, p4_err)
    p1 = (
        ('\\True Tổng tỉ lệ phần trăm ghi trong bảng là $%d\\%%$' % sum_err,
         'Đúng. $%d\\%% + %d\\%% + %d\\%% + %d\\%% = %d\\%%$.' % (p1_v, p2_v, p3_v, p4_err, sum_err)),
        ('Tổng tỉ lệ phần trăm ghi trong bảng đúng bằng $100\\%$',
         'Sai. Tổng trong bảng là $%d\\%% \\neq 100\\%%$.' % sum_err),
    )
    p2 = (
        ('\\True Bảng số liệu trên không hợp lí vì tổng các tỉ lệ phần trăm khác $100\\%$',
         'Đúng. Bốn tập hợp con rời nhau tạo thành toàn thể thì tổng tỉ lệ phải bằng $100\\%%$, nhưng ở đây là $%d\\%%$.' % sum_err),
        ('Bảng số liệu trên hoàn toàn hợp lí vì mỗi ô đều nhỏ hơn $100\\%$',
         'Sai. Ngoài việc mỗi ô từ $0\\%$ đến $100\\%$, tổng các phần rời nhau phải bằng $100\\%$.'),
    )
    p3 = (
        ('\\True Số phần tử thực tế thuộc tập $K_1$ là $%d$ phần tử' % (n_tot * p1_v // 100),
         'Đúng. $%d\\%%$ của $%d$ là $\\dfrac{%d}{100} \\cdot %d = %d$.' % (p1_v, n_tot, p1_v, n_tot, n_tot * p1_v // 100)),
        ('Số phần tử thuộc tập $K_2$ là $%d$ phần tử' % (n_tot * p2_v // 100 + 5),
         'Sai. $%d\\%%$ của $%d$ là $%d$.' % (p2_v, n_tot, n_tot * p2_v // 100)),
    )
    p4 = (
        ('\\True Nếu chỉ sửa ô của $K_4$ cho bảng hợp lí thì tỉ lệ của $K_4$ phải là $%d\\%%$' % p4_good,
         'Đúng. $100\\%% - (%d\\%% + %d\\%% + %d\\%%) = %d\\%%$.' % (p1_v, p2_v, p3_v, p4_good)),
        ('Tỉ lệ của $K_4$ sửa lại cho đúng là $%d\\%%$' % (p4_good + 10),
         'Sai. Tỉ lệ đúng của $K_4$ là $%d\\%%$.' % p4_good),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
