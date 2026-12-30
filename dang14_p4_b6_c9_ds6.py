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
def bt_dang14_p4_b6_c9_ds6(self):
    while True:
        n = random.choice([40, 50, 80, 100])
        c_ss = random.randint(6, n // 3)
        c_sn = random.randint(6, n // 3)
        c_ns = random.randint(6, n // 3)
        c_nn = n - (c_ss + c_sn + c_ns)
        if c_nn >= 6:
            break
    k_same = c_ss + c_nn
    k_diff = c_sn + c_ns
    k_atn = n - c_ss
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\nKết quả & $(S; S)$ & $(S; N)$ & $(N; S)$ & $(N; N)$ \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (c_ss, c_sn, c_ns, c_nn)
    fmt = lambda k: ('\\dfrac{%d}{%d}' % (Fraction(k, n).numerator, Fraction(k, n).denominator), _fmt_dec(Decimal(k * 100) / Decimal(n)))
    fsame, psame = fmt(k_same)
    fdiff, pdiff = fmt(k_diff)
    fatn, patn = fmt(k_atn)
    fss, pss = fmt(c_ss)
    noidungcauhoi = (
        'Tung đồng thời hai đồng xu cân đối phân biệt (thứ nhất và thứ hai) qua $%d$ lần và ghi bảng kết quả ($S$: sấp, $N$: ngửa):\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm (phân số tối giản và phần trăm) của hai sự kiện: “Hai đồng xu ra cùng mặt” và “Hai đồng xu ra hai mặt khác nhau”.\n'
        '\\item Tính xác suất thực nghiệm của sự kiện “Có ít nhất một đồng xu ra mặt Ngửa” và nêu mối liên hệ với xác suất thực nghiệm của sự kiện “Cả hai đồng xu cùng ra mặt Sấp”.\n'
        '\\end{enumEX}'
    ) % (n, tbl)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Số lần hai đồng xu ra cùng mặt ($(S; S)$ và $(N; N)$) là $%d + %d = %d$.\\\\\n'
        'Xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Số lần hai đồng xu ra hai mặt khác nhau ($(S; N)$ và $(N; S)$) là $%d + %d = %d$.\\\\\n'
        'Xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item - Số lần có ít nhất một mặt Ngửa là $%d + %d + %d = %d$, nên xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Xác suất thực nghiệm của sự kiện “Cả hai cùng Sấp” là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        'Tổng hai xác suất này đúng bằng $%s\\%% + %s\\%% = 100\\%% = 1$ (hai sự kiện bù nhau).\n'
        '\\end{enumEX}'
    ) % (
        c_ss, c_nn, k_same, k_same, n, fsame, psame,
        c_sn, c_ns, k_diff, k_diff, n, fdiff, pdiff,
        c_sn, c_ns, c_nn, k_atn, k_atn, n, fatn, patn,
        c_ss, n, fss, pss, patn, pss
    )
    return _p4_wrap(noidungcauhoi, loigiai)
