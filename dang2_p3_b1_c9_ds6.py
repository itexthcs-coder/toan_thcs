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


def bt_dang2_p3_b1_c9_ds6(self):
    n_tot = random.choice([45, 50, 60, 75])
    f1 = random.randint(10, 15)
    f2 = random.randint(9, 14)
    f3 = random.randint(8, 12)
    f4 = random.randint(5, 9)
    f5_true = n_tot - (f1 + f2 + f3 + f4)
    while f5_true <= 2:
        f1 -= 1
        f5_true = n_tot - (f1 + f2 + f3 + f4)
    err = random.choice([2, 3, -2])
    f5_bad = max(1, f5_true + err)
    if f5_bad == f5_true:
        f5_bad = f5_true + 1
    noidungcauhoi = (
        'Khi thống kê kết quả của đúng $%d$ lần thực hiện thí nghiệm (mỗi lần nhận một giá trị $1, 2, 3, 4$ hoặc $5$), người ghi chép lập được bảng sau nhưng đã ghi nhầm duy nhất số lần xuất hiện của giá trị $5$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\n'
        'Giá trị & $1$ & $2$ & $3$ & $4$ & $5$ \\\\\n'
        '\\hline\n'
        'Số lần & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Hãy tìm số đúng cần điền vào ô của giá trị $5$ để bảng thống kê hợp lí.'
    ) % (n_tot, f1, f2, f3, f4, f5_bad)
    kq_str = str(f5_true)
    s4 = f1 + f2 + f3 + f4
    loigiai = ('Tổng số lần xuất hiện của các giá trị $1, 2, 3, 4$ là: $%d + %d + %d + %d = %d$.\\\\\nĐể tổng số lần bằng đúng $%d$ phép thử, giá trị đúng ở ô của giá trị $5$ phải là: $%d - %d = %d$.\\\\\nVậy đáp án là $%d$.' % (f1, f2, f3, f4, s4, n_tot, n_tot, s4, f5_true, f5_true))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
