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


def bt_dang10_p4_b2_c9_ds6(self):
    k = random.choice([2, 3, 4])
    x_val = random.randint(2, 5) * k
    a = random.randint(2, 5) * k
    b = x_val
    c = 2 * x_val
    d = x_val + k
    tot = a + b + c + d
    tot_icons = tot // k
    vals_named = [('A', a), ('B', b), ('C', c), ('D', d)]
    ordered = sorted(vals_named, key=lambda t: t[1])
    noidungcauhoi = (
        'Bảng thống kê số lượng của bốn nhóm đối tượng $A, B, C, D$ được cho như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số lượng & $%d$ & $x$ & $2x$ & $x + %d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Khi biểu diễn bảng trên bằng biểu đồ tranh với quy ước mỗi biểu tượng ứng với $%d$ đối tượng, người ta dùng tất cả $%d$ biểu tượng nguyên.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng số lượng đối tượng của cả bảng, tìm $x$ và hoàn thiện bảng thống kê.\n'
        '\\item Sắp xếp bốn nhóm theo thứ tự số lượng tăng dần.\n'
        '\\end{enumEX}'
    ) % (a, k, k, tot_icons)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng số lượng của cả bốn nhóm là: $%d \\cdot %d = %d$.\\\\\n'
        'Ta có: $%d + x + 2x + (x + %d) = %d \\Rightarrow 4x + %d = %d \\Rightarrow 4x = %d \\Rightarrow x = %d$.\\\\\n'
        'Suy ra $B = %d$, $C = %d$, $D = %d$.\\\\\n'
        'Bảng thống kê hoàn chỉnh:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số lượng & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Thứ tự số lượng tăng dần là: %s.\n'
        '\\end{enumEX}'
    ) % (tot_icons, k, tot, a, k, tot, a + k, tot, 4 * x_val, x_val, b, c, d, a, b, c, d, ', '.join('$%s$ ($%d$)' % (nm, v) for nm, v in ordered))
    return _p4_wrap(noidungcauhoi, loigiai)
