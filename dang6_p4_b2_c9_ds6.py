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


def bt_dang6_p4_b2_c9_ds6(self):
    k = random.choice([3, 4, 5])
    na, nb, nc, nd = random.sample(range(2, 6), 4)
    a, b, c, d = na * k, nb * k, nc * k, nd * k
    tot = a + b + c + d
    diff_bd = abs(b - d)
    rel = 'nhiều hơn' if b > d else 'ít hơn'
    noidungcauhoi = (
        'Bảng thống kê số liệu của bốn đối tượng $A, B, C, D$ có tổng cộng bằng $%d$, nhưng hai ô của $B$ và $D$ bị mờ:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Đối tượng & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số liệu & $%d$ & ? & $%d$ & ? \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Biết số liệu của $B$ %s số liệu của $D$ đúng $%d$ đơn vị.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm giá trị của $B, D$ và viết lại bảng thống kê hoàn chỉnh.\n'
        '\\item Khi biểu diễn bảng hoàn chỉnh bằng biểu đồ tranh với quy ước mỗi biểu tượng ứng với $%d$ đơn vị, nêu số biểu tượng cần vẽ cho mỗi hàng.\n'
        '\\end{enumEX}'
    ) % (tot, a, c, rel, diff_bd, k)
    if b > d:
        step_bd = 'Số liệu của $B$ là: $(%d + %d) : 2 = %d$; số liệu của $D$ là: $%d - %d = %d$.' % (b + d, diff_bd, b, b + d, b, d)
    else:
        step_bd = 'Số liệu của $D$ là: $(%d + %d) : 2 = %d$; số liệu của $B$ là: $%d - %d = %d$.' % (b + d, diff_bd, d, b + d, d, b)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng số liệu của $B$ và $D$ là: $%d - (%d + %d) = %d$.\\\\\n'
        '%s\\\\\n'
        'Bảng hoàn chỉnh:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Đối tượng & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số liệu & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Với mỗi biểu tượng ứng với $%d$ đơn vị, số biểu tượng cần vẽ lần lượt là: $A$: $%d$, $B$: $%d$, $C$: $%d$, $D$: $%d$ (tổng cộng $%d$ biểu tượng).\n'
        '\\end{enumEX}'
    ) % (tot, a, c, b + d, step_bd, a, b, c, d, k, na, nb, nc, nd, na + nb + nc + nd)
    return _p4_wrap(noidungcauhoi, loigiai)
