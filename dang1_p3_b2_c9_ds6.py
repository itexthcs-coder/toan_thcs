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


def bt_dang1_p3_b2_c9_ds6(self):
    k = random.choice([2, 3, 4])
    n1, n2, n3, n4 = random.randint(2, 4) * k, random.randint(2, 4) * k, random.randint(1, 3) * k, random.randint(1, 3) * k
    while n1 + n2 + n3 + n4 > 28:
        n1 = random.randint(1, 3) * k
        n2 = random.randint(1, 3) * k
        n3 = random.randint(1, 2) * k
        n4 = random.randint(1, 2) * k
    raw = ['A'] * n1 + ['B'] * n2 + ['C'] * n3 + ['D'] * n4
    random.shuffle(raw)
    tot = len(raw)
    ans = (n1 + n2) // k
    kq_str = str(ans)
    raw_txt = ', '.join('$%s$' % c for c in raw)
    noidungcauhoi = 'Cho dãy dữ liệu gồm $%d$ kí tự:\\\\\n%s.\\\\\nNếu lập bảng thống kê rồi vẽ biểu đồ tranh biểu diễn tổng số lần xuất hiện của cả hai kí tự $A$ và $B$ với quy ước mỗi biểu tượng ứng với $%d$ lần thì cần vẽ bao nhiêu biểu tượng nguyên?' % (tot, raw_txt, k)
    loigiai = 'Kiểm đếm từ dãy dữ liệu, kí tự $A$ xuất hiện $%d$ lần, kí tự $B$ xuất hiện $%d$ lần.\\\\\nTổng số lần xuất hiện của $A$ và $B$ là: $%d + %d = %d$.\\\\\nSố biểu tượng nguyên cần vẽ là: $%d : %d = %d$. Vậy đáp án là $%d$.' % (n1, n2, n1, n2, n1 + n2, n1 + n2, k, ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
