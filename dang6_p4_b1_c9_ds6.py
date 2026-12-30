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


def bt_dang6_p4_b1_c9_ds6(self):
    # A + B + C + D = N; cho A = a; B = 2*C; D = C + d
    c_val = random.randint(10, 18)
    b_val = 2 * c_val
    d_diff = random.choice([4, 6, 8])
    d_val = c_val + d_diff
    a_val = random.choice([15, 20, 25])
    n_tot = a_val + b_val + c_val + d_val
    noidungcauhoi = (
        'Tổng số lần xuất hiện của bốn loại đối tượng $A, B, C, D$ trong một cuộc điều tra gồm $%d$ lần quan sát được ghi ở bảng dưới đây (một số ô bị che khuất bởi dấu $?$):\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Đối tượng & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số lần & $%d$ & $?$ & $?$ & $?$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Biết số lần của $B$ gấp $2$ lần số lần của $C$ và số lần của $D$ nhiều hơn số lần của $C$ đúng $%d$ lần.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm số lần xuất hiện của mỗi đối tượng $B, C, D$ và hoàn thiện lại bảng.\n'
        '\\item Sắp xếp bốn đối tượng theo thứ tự số lần xuất hiện giảm dần.\n'
        '\\end{enumEX}'
    ) % (n_tot, a_val, d_diff)
    ordered = sorted([(a_val, 'A'), (b_val, 'B'), (c_val, 'C'), (d_val, 'D')], key=lambda t: (-t[0], t[1]))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng số lần của ba đối tượng $B, C, D$ là: $%d - %d = %d$.\\\\\n'
        'Gọi số lần xuất hiện của $C$ là $x$ ($x \\in \\mathbb{N}^*$), khi đó số lần của $B$ là $2x$ và số lần của $D$ là $x + %d$.\\\\\n'
        'Ta có: $2x + x + (x + %d) = %d \\Rightarrow 4x + %d = %d \\Rightarrow 4x = %d \\Rightarrow x = %d$.\\\\\n'
        'Vậy $C$ có $%d$ lần, $B$ có $2 \\cdot %d = %d$ lần và $D$ có $%d + %d = %d$ lần.\\\\\n'
        'Bảng hoàn chỉnh:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Đối tượng & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số lần & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Thứ tự số lần giảm dần là: %s.\n'
        '\\end{enumEX}'
    ) % (n_tot, a_val, n_tot - a_val, d_diff, d_diff, n_tot - a_val, d_diff, n_tot - a_val, n_tot - a_val - d_diff, c_val, c_val, c_val, b_val, c_val, d_diff, d_val, a_val, b_val, c_val, d_val, ', '.join('$%s$ ($%d$)' % (nm, val) for val, nm in ordered))
    return _p4_wrap(noidungcauhoi, loigiai)
