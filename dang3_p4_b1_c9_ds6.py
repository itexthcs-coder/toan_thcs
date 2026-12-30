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


def bt_dang3_p4_b1_c9_ds6(self):
    n_tot = random.choice([50, 60, 80])
    f1 = random.randint(10, 16)
    f2 = random.randint(12, 18)
    f3 = random.randint(8, 14)
    f4 = n_tot - (f1 + f2 + f3)
    while f4 <= 4:
        f1 -= 1
        f4 = n_tot - (f1 + f2 + f3)
    if f2 == f4:
        f2 += 2
        f4 -= 2
    err1 = random.choice([2, 3])
    err2 = random.choice([-2, 4])
    f2_bad = f2 + err1
    f4_bad = max(1, f4 + err2)
    if f2_bad + f4_bad == f2 + f4:
        f4_bad += 2
    sum_bad = f1 + f2_bad + f3 + f4_bad
    if f2 > f4:
        rel_txt = 'nhiều hơn số lần đúng của $D$ đúng $%d$ lần' % (f2 - f4)
        calc_bd = 'Số lần đúng của $B$ là: $(%d + %d) : 2 = %d$; số lần đúng của $D$ là: $%d - %d = %d$.' % (f2 + f4, f2 - f4, f2, f2 + f4, f2, f4)
    else:
        rel_txt = 'ít hơn số lần đúng của $D$ đúng $%d$ lần' % (f4 - f2)
        calc_bd = 'Số lần đúng của $D$ là: $(%d + %d) : 2 = %d$; số lần đúng của $B$ là: $%d - %d = %d$.' % (f2 + f4, f4 - f2, f4, f2 + f4, f4, f2)
    noidungcauhoi = (
        'Thực hiện đúng $%d$ phép thử, mỗi lần nhận một trong bốn kết quả $A, B, C, D$. Khi lập bảng thống kê dưới đây, người ghi bị nhầm lẫn ở hai ô của kết quả $B$ và $D$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Kết quả & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số lần & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy chỉ ra điểm bất hợp lí của bảng thống kê trên.\n'
        '\\item Biết hai ô $A$ và $C$ ghi chính xác, đồng thời số lần đúng của kết quả $B$ %s. Hãy tìm số lần đúng của $B, D$ và viết lại bảng thống kê đúng.\n'
        '\\end{enumEX}'
    ) % (n_tot, f1, f2_bad, f3, f4_bad, rel_txt)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng số lần ghi trong bảng là: $%d + %d + %d + %d = %d$, khác với $%d$ phép thử ban đầu, nên bảng chưa hợp lí.\n'
        '\\item Tổng số lần đúng của hai kết quả $B$ và $D$ là: $%d - (%d + %d) = %d$.\\\\\n'
        '%s\\\\\n'
        'Bảng thống kê đúng là:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Kết quả & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số lần & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\end{enumEX}'
    ) % (f1, f2_bad, f3, f4_bad, sum_bad, n_tot, n_tot, f1, f3, f2 + f4, calc_bd, f1, f2, f3, f4)
    return _p4_wrap(noidungcauhoi, loigiai)
