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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang14_p3_b4_c9_ds6(self):
    d = random.choice([4, 5, 6, 7])
    while True:
        k1 = random.sample(range(2, 11), 4)
        k2 = random.sample(range(2, 11), 4)
        all_k = k1 + k2
        g_k = math.gcd(*all_k)
        if g_k == 1 and sum(k1) != sum(k2):
            break
    v1 = [k * d for k in k1]
    v2 = [k * d for k in k2]
    ans = sum(k1) - sum(k2)
    kq_str = str(ans)
    noidungcauhoi = (
        'Cho bảng thống kê hai dãy số liệu $I$ và $II$ gồm bốn nhóm:\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Dãy $I$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Dãy $II$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Khi vẽ biểu đồ cột kép chọn bước chia trục đứng $d$ là ước chung lớn nhất của cả tám số liệu trên, tính hiệu giữa tổng số khoảng chia của bốn cột dãy $I$ với tổng số khoảng chia của bốn cột dãy $II$.'
    ) % (v1[0], v1[1], v1[2], v1[3], v2[0], v2[1], v2[2], v2[3])
    loigiai = 'Ta có $\\text{ƯCLN}(%s) = %d$.\\\\\nSố khoảng chia của bốn cột dãy $I$ là $%s$ (tổng $%d$).\\\\\nSố khoảng chia của bốn cột dãy $II$ là $%s$ (tổng $%d$).\\\\\nHiệu cần tìm là $%d - %d = %d$. Vậy đáp án là $%d$.' % (
        ', '.join(str(x) for x in v1 + v2), d,
        ', '.join(str(x) for x in k1), sum(k1),
        ', '.join(str(x) for x in k2), sum(k2),
        sum(k1), sum(k2), ans, ans
    )
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
