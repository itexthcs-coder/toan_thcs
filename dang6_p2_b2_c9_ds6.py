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


def bt_dang6_p2_b2_c9_ds6(self):
    g = random.choice([4, 5, 6, 7, 8, 9])
    mults = random.choice([(2, 3, 4, 5), (1, 3, 4, 6), (2, 3, 5, 7), (1, 2, 3, 5)])
    vals = [g * m for m in mults]
    tot_icons = sum(mults)
    noidungcauhoi = (
        'Cho bảng thống kê số lượng phần tử của bốn tập hợp:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Tập hợp & $M_1$ & $M_2$ & $M_3$ & $M_4$ \\\\\n'
        '\\hline\n'
        'Số phần tử & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Khi biểu diễn bảng trên bằng biểu đồ tranh chỉ dùng các biểu tượng nguyên, xét tính đúng sai của các khẳng định sau:'
    ) % (vals[0], vals[1], vals[2], vals[3])
    p1 = (
        ('\\True Ta có $\\text{ƯCLN}(%d, %d, %d, %d) = %d$' % (vals[0], vals[1], vals[2], vals[3], g),
         'Đúng. Bốn số $%d, %d, %d, %d$ có ước chung lớn nhất là $%d$.' % (vals[0], vals[1], vals[2], vals[3], g)),
        ('Ước chung lớn nhất của bốn số liệu trong bảng là $%d$' % (g * 2),
         'Sai. Các số trong bảng không cùng chia hết cho $%d$; $\\text{ƯCLN}$ bằng $%d$.' % (g * 2, g)),
    )
    p2 = (
        ('\\True Nếu quy ước mỗi biểu tượng ứng với $%d$ phần tử thì có thể vẽ hoàn toàn bằng biểu tượng nguyên (không cần nửa biểu tượng)' % g,
         'Đúng. Vì mọi số liệu đều chia hết cho $%d$.' % g),
        ('Nếu quy ước mỗi biểu tượng ứng với $%d$ phần tử thì vẫn cần dùng nửa biểu tượng ở ít nhất một hàng' % g,
         'Sai. Vì tất cả bốn số liệu đều chia hết cho $%d$ nên chỉ cần biểu tượng nguyên.' % g),
    )
    p3 = (
        ('\\True Với quy ước mỗi biểu tượng ứng với $%d$ phần tử, cần vẽ tổng cộng $%d$ biểu tượng cho cả bốn hàng' % (g, tot_icons),
         'Đúng. Số biểu tượng từng hàng là $%d, %d, %d, %d$, tổng cộng $%d$ biểu tượng.' % (mults[0], mults[1], mults[2], mults[3], tot_icons)),
        ('Với quy ước mỗi biểu tượng ứng với $%d$ phần tử, hàng $M_4$ cần vẽ $%d$ biểu tượng' % (g, mults[3] + 2),
         'Sai. Hàng $M_4$ cần vẽ $%d : %d = %d$ biểu tượng.' % (vals[3], g, mults[3])),
    )
    bad_k = g + 1 if g % 2 == 0 else g + 2
    p4 = (
        ('\\True Không thể chọn quy ước mỗi biểu tượng nguyên ứng với $%d$ phần tử mà không phải chia nhỏ biểu tượng' % bad_k,
         'Đúng. Vì trong bốn số $%d, %d, %d, %d$ có số không chia hết cho $%d$.' % (vals[0], vals[1], vals[2], vals[3], bad_k)),
        ('Có thể chọn quy ước mỗi biểu tượng nguyên ứng với $%d$ phần tử mà vẫn biểu diễn mọi hàng bằng số tự nhiên các biểu tượng nguyên' % bad_k,
         'Sai. Vì $%d$ không phải là ước chung của cả bốn số liệu đã cho.' % bad_k),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
