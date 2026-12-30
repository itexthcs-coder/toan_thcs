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
def bt_dang7_p4_b6_c9_ds6(self):
    while True:
        n = random.choice([50, 80, 100])
        cx = random.randint(8, n // 3)
        cy = random.randint(8, n // 3)
        cz = random.randint(8, n // 3)
        ct = n - (cx + cy + cz)
        if ct >= 8:
            fz = Fraction(cz, n)
            fxt = Fraction(cx + ct, n)
            fnot_y = Fraction(n - cy, n)
            fzt = Fraction(cz + ct, n)
            break
    s_fz = '\\dfrac{%d}{%d}' % (fz.numerator, fz.denominator)
    s_fxt = '\\dfrac{%d}{%d}' % (fxt.numerator, fxt.denominator)
    s_fnoty = '\\dfrac{%d}{%d}' % (fnot_y.numerator, fnot_y.denominator)
    s_fzt = '\\dfrac{%d}{%d}' % (fzt.numerator, fzt.denominator)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\nKết quả & $X$ & $Y$ & $Z$ & $T$ \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $?$ & $?$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (cx, cy)
    noidungcauhoi = (
        'Thực hiện một phép thử $%d$ lần với $4$ kết quả có thể là $X, Y, Z, T$, bảng thống kê còn thiếu số lần của $Z$ và $T$:\\\\\n%s\n'
        'Biết xác suất thực nghiệm của sự kiện “Thu được $Z$” bằng $%s$, còn xác suất thực nghiệm của sự kiện “Thu được $X$ hoặc $T$” bằng $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm số lần xuất hiện của $Z$ và của $T$.\n'
        '\\item Tính xác suất thực nghiệm của sự kiện “Không thu được $Y$” và sự kiện “Thu được $Z$ hoặc $T$”.\n'
        '\\end{enumEX}'
    ) % (n, tbl, s_fz, s_fxt)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Số lần xuất hiện của $Z$ là: $%d \\cdot %s = %d$ (lần).\\\\\n'
        '- Tổng số lần của $X$ và $T$ là: $%d \\cdot %s = %d$ (lần), suy ra số lần xuất hiện của $T$ là: $%d - %d = %d$ (lần).\\\\\n'
        'Kiểm tra tổng: $%d + %d + %d + %d = %d$.\n'
        '\\item - Số lần không thu được $Y$ là $%d - %d = %d$, nên xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s$.\\\\\n'
        '- Số lần thu được $Z$ hoặc $T$ là $%d + %d = %d$, nên xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s$.\n'
        '\\end{enumEX}'
    ) % (
        n, s_fz, cz,
        n, s_fxt, cx + ct, cx + ct, cx, ct,
        cx, cy, cz, ct, n,
        n, cy, n - cy, n - cy, n, s_fnoty,
        cz, ct, cz + ct, cz + ct, n, s_fzt
    )
    return _p4_wrap(noidungcauhoi, loigiai)
