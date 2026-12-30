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


def bt_dang9_p3_b1_c9_ds6(self):
    # Chon cap (mx, mn) cho thuong dep <= 9,99 va <= 4 ky tu
    mx, mn, res_str = random.choice([
        (18, 4, '4,5'),
        (15, 6, '2,5'),
        (21, 6, '3,5'),
        (22, 8, '2,75'),
        (18, 8, '2,25'),
        (27, 4, '6,75'),
        (26, 4, '6,5'),
        (28, 8, '3,5'),
    ])
    m1 = random.randint(mn + 1, mx - 1)
    m2 = random.randint(mn + 1, mx - 1)
    vals = [mx, mn, m1, m2]
    random.shuffle(vals)
    kq_str = res_str
    noidungcauhoi = (
        'Bảng thống kê số lần xuất hiện của bốn kí hiệu $K_1, K_2, K_3, K_4$ như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Kí hiệu & $K_1$ & $K_2$ & $K_3$ & $K_4$ \\\\\n'
        '\\hline\n'
        'Số lần & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Số lần xuất hiện của kí hiệu nhiều nhất gấp bao nhiêu lần số lần của kí hiệu ít nhất? (Viết kết quả dưới dạng số thập phân dùng dấu phẩy).'
    ) % tuple(vals)
    loigiai = ('Số lần xuất hiện lớn nhất là $%d$, nhỏ nhất là $%d$.\\\\\nThương của chúng là: $%d : %d = %s$. Vậy đáp án là $%s$.' % (mx, mn, mx, mn, res_str, res_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
